"""Custom thumbnail processing for Cloudinary storage.

This module provides a CloudinaryProcessedImage class that extends ProcessedImage
to handle images stored in Cloudinary by fetching them via HTTP instead of
local file access.
"""
from io import BytesIO

import requests
from PIL import Image

from saleor.thumbnail.utils import ProcessedImage


class CloudinaryProcessedImage(ProcessedImage):
    """ProcessedImage that can fetch images from Cloudinary URLs."""

    def retrieve_image(self):
        """Return a PIL Image instance, fetching from URL if needed."""
        image = self.image_source

        if isinstance(self.image_source, str):
            # Check if it's a Cloudinary URL
            if self.is_cloudinary_url(self.image_source):
                # Fetch from URL
                response = requests.get(self.get_full_url(self.image_source), timeout=10)
                response.raise_for_status()
                image = BytesIO(response.content)
            else:
                # Open from storage (fallback)
                image = self.storage.open(self.image_source, "rb")

        image_format = self.get_image_metadata_from_file(image)
        return (Image.open(image), image_format)

    def is_cloudinary_url(self, url_or_path):
        """Check if the path is a Cloudinary resource."""
        return (
            url_or_path.startswith(("http://res.cloudinary.com/", "https://res.cloudinary.com/"))
            or "cloudinary.com" in url_or_path
            or url_or_path.startswith("media/")  # Cloudinary paths start with media/
        )

    def get_full_url(self, path):
        """Convert a Cloudinary path to full URL."""
        if path.startswith("http"):
            return path

        # If it's a relative path, get URL from storage
        return self.storage.url(path)
