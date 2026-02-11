#!/bin/bash
# Script para parar o Odoo

echo "🛑 Parando Odoo..."
docker compose down

echo ""
echo "✅ Odoo parado!"
echo ""
echo "Para iniciar novamente: ./iniciar.sh"
