from django.contrib.auth import get_user_model

User = get_user_model()

# Criar/atualizar primeiro usuário
email1 = "guilhermemiotto2017@gmail.com"
password = "BellaFloraADM"

if User.objects.filter(email=email1).exists():
    user1 = User.objects.get(email=email1)
    user1.set_password(password)
    user1.is_superuser = True
    user1.is_staff = True
    user1.is_active = True
    user1.save()
    print(f"✅ Superusuário ATUALIZADO: {user1.email}")
else:
    user1 = User.objects.create_superuser(email=email1, password=password)
    print(f"✅ Superusuário CRIADO: {user1.email}")

# Criar/atualizar segundo usuário
email2 = "francisconaclegondo@gmail.com"

if User.objects.filter(email=email2).exists():
    user2 = User.objects.get(email=email2)
    user2.set_password(password)
    user2.is_superuser = True
    user2.is_staff = True
    user2.is_active = True
    user2.save()
    print(f"✅ Superusuário ATUALIZADO: {user2.email}")
else:
    user2 = User.objects.create_superuser(email=email2, password=password)
    print(f"✅ Superusuário CRIADO: {user2.email}")

print("\n🎉 Ambos os superusuários estão prontos!")
print(f"Email 1: {email1}")
print(f"Email 2: {email2}")
print(f"Senha: {password}")
