#!/usr/bin/env python3
"""
Script para instalar módulos do Odoo automaticamente via XML-RPC
"""
import xmlrpc.client
import time
import sys

# Configurações
url = "http://localhost:8069"
db = "database-odoo"  # Nome do banco criado pelo usuário
username = "admin"
password = "admin"

print("🚀 Instalador Automático de Módulos Odoo")
print("=" * 50)

# Aguardar Odoo iniciar
print("\n⏳ Aguardando Odoo iniciar...")
max_attempts = 30
for attempt in range(max_attempts):
    try:
        common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
        version = common.version()
        print(f"✅ Odoo {version['server_version']} está rodando!")
        break
    except Exception as e:
        if attempt < max_attempts - 1:
            time.sleep(2)
        else:
            print(f"❌ Erro: Não foi possível conectar ao Odoo após {max_attempts} tentativas")
            print(f"   Certifique-se de que o Odoo está rodando em {url}")
            sys.exit(1)

# Autenticar
print("\n🔐 Autenticando...")
try:
    uid = common.authenticate(db, username, password, {})
    if not uid:
        print("❌ Erro: Falha na autenticação. Verifique usuário e senha.")
        sys.exit(1)
    print(f"✅ Autenticado como {username} (UID: {uid})")
except Exception as e:
    print(f"❌ Erro na autenticação: {e}")
    sys.exit(1)

# Conectar aos modelos
models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

# Módulos para instalar
modulos_instalar = ['fleet', 'board', 'controle_combustivel']

print("\n📦 Instalando módulos...")
print("-" * 50)

for modulo in modulos_instalar:
    try:
        print(f"\n🔍 Verificando módulo '{modulo}'...")

        # Buscar o módulo
        module_ids = models.execute_kw(
            db, uid, password,
            'ir.module.module', 'search',
            [[['name', '=', modulo]]]
        )

        if not module_ids:
            print(f"   ⚠️  Módulo '{modulo}' não encontrado. Pulando...")
            continue

        # Obter estado do módulo
        module = models.execute_kw(
            db, uid, password,
            'ir.module.module', 'read',
            [module_ids], {'fields': ['name', 'state']}
        )[0]

        estado = module['state']

        if estado == 'installed':
            print(f"   ✅ Módulo '{modulo}' já está instalado")
        elif estado == 'to install':
            print(f"   ⏳ Módulo '{modulo}' já está marcado para instalação")
        elif estado in ['uninstalled', 'to upgrade']:
            print(f"   ⚙️  Instalando módulo '{modulo}'...")

            # Marcar para instalação
            models.execute_kw(
                db, uid, password,
                'ir.module.module', 'button_immediate_install',
                [module_ids]
            )

            print(f"   ✅ Módulo '{modulo}' instalado com sucesso!")
            time.sleep(2)  # Aguardar um pouco entre instalações
        else:
            print(f"   ⚠️  Módulo '{modulo}' está no estado: {estado}")

    except Exception as e:
        print(f"   ❌ Erro ao instalar '{modulo}': {e}")
        if 'controle_combustivel' in str(modulo):
            print(f"   💡 Verifique os logs: docker logs projeto-web-1")

print("\n" + "=" * 50)
print("✅ Processo de instalação concluído!")
print("\n📍 Acesse: http://localhost:8069")
print("👤 Login: admin")
print("🔑 Senha: admin")
print("\n💡 Se houver erros, verifique:")
print("   - docker logs projeto-web-1")
print("   - Ou instale manualmente pelo navegador")
