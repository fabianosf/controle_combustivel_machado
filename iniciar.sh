#!/bin/bash
# Script para iniciar o Odoo com Docker Compose

echo "🚀 Iniciando Odoo 19..."
docker compose up -d

echo ""
echo "⏳ Aguardando inicialização (10 segundos)..."
sleep 10

echo ""
echo "✅ Odoo está rodando!"
echo "📍 Acesse: http://localhost:8069"
echo "👤 Login: admin"
echo "🔑 Senha: admin"
echo ""
echo "📋 Comandos úteis:"
echo "  - Ver logs: ./logs.sh"
echo "  - Parar: ./parar.sh"
echo "  - Reiniciar: ./reiniciar.sh"
