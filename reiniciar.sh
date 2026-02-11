#!/bin/bash
# Script para reiniciar o Odoo

echo "🔄 Reiniciando Odoo..."
docker restart projeto-web-1

echo ""
echo "⏳ Aguardando reinicialização (8 segundos)..."
sleep 8

echo ""
echo "✅ Odoo reiniciado!"
echo "📍 Acesse: http://localhost:8069"
