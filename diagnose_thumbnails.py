"""
Script de Diagnóstico de Thumbnails
Roda no Railway para verificar por que /thumbnail/ retorna 404
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

from saleor.product.models import ProductMedia
from saleor.thumbnail.models import Thumbnail
from django.conf import settings
from saleor.graphql.core.utils import from_global_id_or_error

print("=" * 80)
print("DIAGNÓSTICO DE THUMBNAILS - BELLA FLORA")
print("=" * 80)

# Pegar um ProductMedia de exemplo
media = ProductMedia.objects.first()
if not media:
    print("❌ Nenhum ProductMedia encontrado no banco!")
    sys.exit(1)

print(f"\n📸 ProductMedia de exemplo:")
print(f"  ID: {media.id}")
print(f"  Product: {media.product.name}")
print(f"  Image field: {media.image}")
print(f"  Image.name: {media.image.name if media.image else 'N/A'}")
print(f"  Image.url: {media.image.url if media.image else 'N/A'}")

# Verificar Global ID
from graphene import Node
global_id = Node.to_global_id("ProductMedia", media.id)
print(f"\n🔑 Global ID: {global_id}")

# Tentar decodificar
try:
    object_type, pk = from_global_id_or_error(global_id, raise_error=True)
    print(f"  ✅ Decodificou: type={object_type}, pk={pk}")
except Exception as e:
    print(f"  ❌ Erro ao decodificar: {e}")

# Verificar se existem thumbnails para este media
thumbnails = Thumbnail.objects.filter(product_media_id=media.id)
print(f"\n📐 Thumbnails existentes: {thumbnails.count()}")
for thumb in thumbnails[:5]:
    print(f"  - Size: {thumb.size}px, Format: {thumb.format or 'default'}")
    print(f"    URL: {thumb.image.url}")

# Verificar configurações
print(f"\n⚙️ CONFIGURAÇÕES:")
print(f"  DEFAULT_FILE_STORAGE: {settings.DEFAULT_FILE_STORAGE}")
print(f"  MEDIA_URL: {settings.MEDIA_URL}")
print(f"  PUBLIC_URL: {settings.PUBLIC_URL}")

# Verificar Cloudinary
if hasattr(settings, 'CLOUDINARY_STORAGE'):
    print(f"  CLOUDINARY_STORAGE: {settings.CLOUDINARY_STORAGE}")

# Verificar se USE_CLOUDINARY está ativo
try:
    from saleor.thumbnail.cloudinary_utils import CloudinaryProcessedImage
    print(f"  ✅ CloudinaryProcessedImage importado com sucesso")
except ImportError as e:
    print(f"  ❌ Erro ao importar CloudinaryProcessedImage: {e}")

# Tentar gerar thumbnail manualmente
print(f"\n🔨 Tentando gerar thumbnail de 4096px...")
try:
    from saleor.thumbnail.cloudinary_utils import CloudinaryProcessedImage
    from saleor.thumbnail.utils import get_thumbnail_size

    processor = CloudinaryProcessedImage(media.image.name, 4096, None)
    print(f"  ✅ CloudinaryProcessedImage criado")
    print(f"  Image source: {processor.image_source}")
    print(f"  Size: {processor.size}")

    # Tentar criar thumbnail
    try:
        thumbnail_file, image_format = processor.create_thumbnail()
        print(f"  ✅ Thumbnail criado com sucesso!")
        print(f"  Format: {image_format}")
    except Exception as e:
        print(f"  ❌ Erro ao criar thumbnail: {e}")
        import traceback
        traceback.print_exc()

except Exception as e:
    print(f"  ❌ Erro: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("FIM DO DIAGNÓSTICO")
print("=" * 80)

# Sugestões
print("\n💡 SUGESTÕES:")
if thumbnails.count() == 0:
    print("  1. Nenhum thumbnail foi criado ainda")
    print("  2. Execute a migração de imagens: python migrate_to_cloudinary.py")
elif thumbnails.count() > 0:
    sizes = [t.size for t in thumbnails]
    print(f"  1. Existem thumbnails nos tamanhos: {sorted(set(sizes))}")
    if 4096 not in sizes:
        print(f"  2. Não existe thumbnail de 4096px (usado pelo GraphQL)")
        print(f"  3. O endpoint /thumbnail/ tenta gerar sob demanda mas está falhando")

print("\n  SOLUÇÃO RECOMENDADA:")
print("  - Alterar GraphQL para retornar URLs diretas do Cloudinary")
print("  - Evitar passar pelo endpoint /thumbnail/")
print("  - Usar tamanhos de thumbnail pré-existentes (256, 512, 1024)")
