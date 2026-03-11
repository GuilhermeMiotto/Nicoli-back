"""
Script de Migração de Imagens para Cloudinary
==============================================

Este script migra todas as imagens de produtos do storage local/S3 para o Cloudinary.

Uso:
    python manage.py shell < migrate_to_cloudinary.py

Ou diretamente:
    python migrate_to_cloudinary.py
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'saleor.settings')
django.setup()

import cloudinary
import cloudinary.uploader
from django.conf import settings
from saleor.product.models import ProductMedia

def migrate_images():
    """Migra todas as imagens de produtos para o Cloudinary."""

    print("🌸 MIGRAÇÃO DE IMAGENS PARA CLOUDINARY 🌸")
    print("=" * 60)
    print(f"Cloud Name: {settings.CLOUDINARY_STORAGE['CLOUD_NAME']}")
    print(f"Pasta destino: {settings.CLOUDINARY_STORAGE['FOLDER']}")
    print("=" * 60)

    # Buscar todas as imagens de produtos
    all_media = ProductMedia.objects.filter(type='IMAGE')
    total = all_media.count()

    print(f"\n📊 Total de imagens encontradas: {total}")

    if total == 0:
        print("✅ Nenhuma imagem para migrar!")
        return

    migrated = 0
    errors = 0
    skipped = 0

    for i, media in enumerate(all_media, 1):
        try:
            image_url = media.image.url

            # Se já é URL do Cloudinary, pular
            if 'cloudinary.com' in image_url:
                print(f"[{i}/{total}] ⏭️  Pulando (já está no Cloudinary): {media.product.name}")
                skipped += 1
                continue

            print(f"\n[{i}/{total}] 📤 Migrando: {media.product.name}")
            print(f"    URL atual: {image_url}")

            # Upload para Cloudinary
            result = cloudinary.uploader.upload(
                image_url,
                folder=settings.CLOUDINARY_STORAGE['FOLDER'],
                public_id=f"{media.product.slug}-{media.id}",
                overwrite=False,
                resource_type="image",
                invalidate=True
            )

            new_url = result['secure_url']
            print(f"    ✅ Nova URL: {new_url}")

            # Atualizar URL no banco (se necessário)
            # media.image = new_url
            # media.save()

            migrated += 1

        except Exception as e:
            print(f"    ❌ ERRO: {str(e)}")
            errors += 1

    print("\n" + "=" * 60)
    print("📊 RESULTADO DA MIGRAÇÃO")
    print("=" * 60)
    print(f"✅ Migradas com sucesso: {migrated}")
    print(f"⏭️  Puladas (já no Cloudinary): {skipped}")
    print(f"❌ Erros: {errors}")
    print(f"📦 Total processadas: {total}")
    print("=" * 60)

    if errors == 0:
        print("\n🎉 MIGRAÇÃO CONCLUÍDA COM SUCESSO! 🎉")
    else:
        print(f"\n⚠️  Migração concluída com {errors} erro(s)")


def test_cloudinary_connection():
    """Testa a conexão com o Cloudinary."""
    print("\n🔍 Testando conexão com Cloudinary...")

    try:
        # Tentar fazer upload de uma imagem de teste
        result = cloudinary.uploader.upload(
            "https://via.placeholder.com/300",
            folder="bellaflora/test",
            public_id="test-connection"
        )
        print(f"✅ Conexão OK! URL de teste: {result['secure_url']}")

        # Deletar imagem de teste
        cloudinary.uploader.destroy(result['public_id'])
        print("✅ Imagem de teste deletada")

        return True
    except Exception as e:
        print(f"❌ ERRO na conexão: {str(e)}")
        return False


if __name__ == '__main__':
    print("\n🌸 BellaFlora - Migração de Imagens para Cloudinary\n")

    # Testar conexão primeiro
    if not test_cloudinary_connection():
        print("\n❌ Não foi possível conectar ao Cloudinary!")
        print("Verifique suas credenciais em settings.py")
        sys.exit(1)

    # Pedir confirmação
    print("\n⚠️  ATENÇÃO: Este script vai migrar TODAS as imagens para o Cloudinary.")
    confirm = input("\nDeseja continuar? (s/n): ").lower().strip()

    if confirm == 's':
        migrate_images()
    else:
        print("\n❌ Migração cancelada pelo usuário")
