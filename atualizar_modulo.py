#!/usr/bin/env python3
"""Script para atualizar módulo controle_combustivel"""
import xmlrpc.client

url = "http://localhost:8069"
db = "database-odoo"
username = "admin"
password = "admin"

print("🔄 Atualizando módulo controle_combustivel...")

# Conectar
common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, password, {})

if not uid:
    print("❌ Erro na autenticação")
    exit(1)

models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Buscar módulo
module_ids = models.execute_kw(
    db, uid, password,
    'ir.module.module', 'search',
    [[['name', '=', 'controle_combustivel']]]
)

if not module_ids:
    print("❌ Módulo não encontrado")
    exit(1)

# Fazer upgrade
print("⚙️  Executando upgrade...")
models.execute_kw(
    db, uid, password,
    'ir.module.module', 'button_immediate_upgrade',
    [module_ids]
)

print("✅ Módulo atualizado com sucesso!")
print("🔄 Recarregue a página no navegador (Ctrl+Shift+R)")
