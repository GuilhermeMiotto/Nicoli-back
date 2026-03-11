"""
Diagnóstico de Imagens do Cloudinary
Verifica como as URLs estão sendo geradas para ProductMedia
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductMedia
from django.conf import settings

print("=" * 80)
print("DIAGNÓSTICO DE IMAGENS - BELLA FLORA")
print("=" * 80)

print("\n📋 CONFIGURAÇÕES:")
print(f"PUBLIC_URL: {settings.PUBLIC_URL}")
print(f"MEDIA_URL: {settings.MEDIA_URL}")
print(f"DEFAULT_FILE_STORAGE: {settings.DEFAULT_FILE_STORAGE}")
print(f"CLOUDINARY_STORAGE: {settings.CLOUDINARY_STORAGE}")

print("\n📸 PRIMEIRAS 5 IMAGENS:")
medias = ProductMedia.objects.all()[:5]

for media in medias:
    print(f"\n--- ProductMedia ID: {media.id} ---")
    print(f"Product: {media.product.name}")
    print(f"Image field: {media.image}")
    print(f"Image.name: {media.image.name if media.image else 'N/A'}")
    print(f"Image.url: {media.image.url if media.image else 'N/A'}")
    print(f"External URL: {media.external_url}")

    # Verificar se é URL do Cloudinary
    if media.image:
        url = media.image.url
        is_cloudinary = 'cloudinary.com' in url
        is_absolute = url.startswith('http')
        print(f"✓ É Cloudinary? {is_cloudinary}")
        print(f"✓ É absoluta? {is_absolute}")

print("\n" + "=" * 80)
print("FIM DO DIAGNÓSTICO")
print("=" * 80)
