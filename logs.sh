#!/bin/bash
# Script para ver logs do Odoo em tempo real

echo "📋 Logs do Odoo (Ctrl+C para sair)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

docker logs -f projeto-web-1
