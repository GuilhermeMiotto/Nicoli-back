#!/bin/bash
# Script para iniciar todos os serviços do BellaFlora

echo "🚀 Iniciando serviços BellaFlora..."
echo ""

# Container name
CONTAINER="devcontainer-saleor-1"

# Verificar se o container está rodando
if ! docker ps | grep -q $CONTAINER; then
    echo "❌ Container $CONTAINER não está rodando!"
    echo "   Execute: docker-compose up -d"
    exit 1
fi

echo "✅ Container detectado: $CONTAINER"
echo ""

# Parar serviços antigos se existirem
echo "🧹 Limpando processos antigos..."
docker exec $CONTAINER pkill -f "celery" 2>/dev/null || true
docker exec $CONTAINER pkill -f "manage.py runserver" 2>/dev/null || true
sleep 2

# 1. Iniciar Django
echo "📦 Iniciando servidor Django..."
docker exec -d $CONTAINER sh -c "cd /app && python manage.py runserver 0.0.0.0:8000"
sleep 3

# Verificar se Django iniciou
if curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/graphql/ | grep -q "405\|200"; then
    echo "   ✅ Django rodando em http://localhost:8000"
else
    echo "   ❌ Django falhou ao iniciar"
    exit 1
fi

# 2. Iniciar Celery Worker
echo "⚙️  Iniciando Celery Worker..."
docker exec -d $CONTAINER sh -c "cd /app && celery -A saleor worker --loglevel=info &"
sleep 3
echo "   ✅ Celery Worker iniciado"

# 3. Iniciar Celery Beat
echo "⏰ Iniciando Celery Beat (descontos automáticos)..."
docker exec -d $CONTAINER sh -c "cd /app && celery -A saleor beat --loglevel=info &"
sleep 2
echo "   ✅ Celery Beat iniciado (executa a cada 10 minutos)"

echo ""
echo "=" "================================================"
echo "🎉 TODOS OS SERVIÇOS INICIADOS COM SUCESSO!"
echo "=" "================================================"
echo ""
echo "📊 Serviços disponíveis:"
echo "   🌐 Backend API:    http://localhost:8000/graphql/"
echo "   📊 Dashboard:      http://localhost:9000"
echo "   📧 Mailpit:        http://localhost:8025"
echo ""
echo "🔧 Comandos úteis:"
echo "   Ver processos:     docker exec $CONTAINER ps aux | grep python"
echo "   Logs Django:       docker logs -f $CONTAINER"
echo "   Aplicar descontos: docker exec -w /app $CONTAINER python scripts/apply_cart_discounts.py"
echo ""
echo "⏰ Descontos automáticos: A cada 10 minutos via Celery Beat"
echo ""
