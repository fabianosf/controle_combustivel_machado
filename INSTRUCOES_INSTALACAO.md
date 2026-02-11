# Instruções de Instalação - Odoo 19 Community

## Passo 1 - Instalação do Odoo 19 Community

### Opção 1: Instalação Local (Ubuntu/Debian)

#### Usando Script de Instalação Automatizado

```bash
# 1. Baixar o script de instalação
wget https://raw.githubusercontent.com/Yenthe666/InstallScript/19.0/odoo_install.sh

# 2. Dar permissão de execução
chmod +x odoo_install.sh

# 3. Executar o script
sudo ./odoo_install.sh
```

O script irá:
- Instalar dependências do sistema
- Criar usuário odoo
- Instalar PostgreSQL
- Configurar Odoo 19
- Criar serviço systemd

#### Instalação Manual

```bash
# 1. Atualizar sistema
sudo apt update && sudo apt upgrade -y

# 2. Instalar dependências
sudo apt install -y python3-pip python3-dev python3-venv \
    libxml2-dev libxslt1-dev libldap2-dev libsasl2-dev \
    libtiff5-dev libjpeg8-dev libopenjp2-7-dev zlib1g-dev \
    libfreetype6-dev liblcms2-dev libwebp-dev libharfbuzz-dev \
    libfribidi-dev libxcb1-dev libpq-dev git nodejs npm

# 3. Instalar PostgreSQL
sudo apt install postgresql postgresql-client -y

# 4. Criar usuário odoo no PostgreSQL
sudo su - postgres -c "createuser -s odoo"

# 5. Criar usuário odoo no sistema
sudo adduser --system --home=/opt/odoo --group odoo

# 6. Clonar repositório Odoo 19
sudo git clone --depth 1 --branch 19.0 https://github.com/odoo/odoo /opt/odoo/odoo19

# 7. Criar ambiente virtual Python
sudo python3 -m venv /opt/odoo/odoo19-venv

# 8. Instalar dependências Python
sudo /opt/odoo/odoo19-venv/bin/pip install -r /opt/odoo/odoo19/requirements.txt

# 9. Criar diretório de logs
sudo mkdir /var/log/odoo
sudo chown odoo:odoo /var/log/odoo

# 10. Criar diretório de addons customizados
sudo mkdir /opt/odoo/custom-addons
sudo chown odoo:odoo /opt/odoo/custom-addons
```

### Opção 2: Instalação com Docker

```bash
# 1. Criar docker-compose.yml
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  web:
    image: odoo:19.0
    depends_on:
      - db
    ports:
      - "8069:8069"
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./controle_combustivel:/mnt/extra-addons/controle_combustivel
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=odoo

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_PASSWORD=odoo
      - POSTGRES_USER=odoo
    volumes:
      - odoo-db-data:/var/lib/postgresql/data

volumes:
  odoo-web-data:
  odoo-db-data:
EOF

# 2. Iniciar containers
docker-compose up -d

# 3. Acessar em http://localhost:8069
```

### Opção 3: VPS (Hetzner ou Similar)

```bash
# 1. Criar servidor Ubuntu 22.04 com 2GB RAM
# 2. Conectar via SSH
ssh root@seu-servidor-ip

# 3. Executar script de instalação
wget https://raw.githubusercontent.com/Yenthe666/InstallScript/19.0/odoo_install.sh
chmod +x odoo_install.sh
sudo ./odoo_install.sh

# 4. Configurar firewall
sudo ufw allow 8069/tcp
sudo ufw allow 22/tcp
sudo ufw enable

# 5. Acessar via navegador
http://seu-servidor-ip:8069
```

## Passo 2 - Configuração Inicial do Odoo

### Criar Banco de Dados

1. Acesse `http://localhost:8069` (ou IP do servidor)
2. Na primeira tela, clique em "Create a new database"
3. Preencha:
   - Master Password: (crie uma senha mestra)
   - Database Name: `machadoerp_teste`
   - Email: seu email
   - Password: senha de admin
   - Country: Brazil
   - Demo data: Não marcar (produção) ou Marcar (testes)
4. Clique em "Create database"

### Instalar Módulo Fleet

Antes de instalar o módulo de combustível, instale o módulo Fleet:

1. Acesse **Aplicativos**
2. Remova o filtro "Aplicativos" da busca
3. Procure por "Fleet Management" ou "Frota"
4. Clique em "Instalar"

## Passo 3 - Instalação do Módulo Controle de Combustível

### Copiar Módulo para Addons

```bash
# Se instalação local
sudo cp -r controle_combustivel /opt/odoo/custom-addons/

# Dar permissões
sudo chown -R odoo:odoo /opt/odoo/custom-addons/controle_combustivel

# Reiniciar Odoo
sudo systemctl restart odoo
```

### Atualizar Lista de Módulos

1. Acesse Odoo como administrador
2. Vá em **Configurações** (Settings)
3. Role até o final e clique em **Ativar o modo de desenvolvedor** (Developer Mode)
4. Volte em **Aplicativos** (Apps)
5. Clique em **Atualizar Lista de Aplicativos** (Update Apps List)
6. Confirme a atualização

### Instalar Módulo

1. Na busca de Aplicativos, digite "Combustível"
2. Localize "Controle de Combustível"
3. Clique em "Instalar"
4. Aguarde a instalação

## Passo 4 - Configuração do Módulo

### Criar Usuários de Teste

1. Acesse **Configurações > Usuários e Empresas > Usuários**
2. Crie usuários para teste:

**Usuário Motorista:**
- Nome: João Silva (Motorista)
- Login: motorista@teste.com
- Grupos de Acesso:
  - Controle de Combustível / Motorista

**Usuário Analista:**
- Nome: Maria Santos (Analista)
- Login: analista@teste.com
- Grupos de Acesso:
  - Controle de Combustível / Analista

**Usuário Admin:**
- Nome: Pedro Admin
- Login: admin@teste.com
- Grupos de Acesso:
  - Controle de Combustível / Administrador

### Cadastrar Veículos

1. Acesse **Frota > Veículos**
2. Clique em "Criar"
3. Cadastre veículos de teste:
   - Modelo: Caminhão Betoneira
   - Placa: ABC1234
   - Motorista: João Silva

### Configurar Estoque Inicial

1. Acesse **Controle Combustível > Configurações > Estoque de Combustível**
2. Abra o registro "Tanque Principal de Combustível"
3. Clique em "Adicionar Entrada"
4. Preencha:
   - Data de Entrada: hoje
   - Litros: 3000 (entrada inicial)
   - Valor Unitário: 5.50
   - Fornecedor: (criar um fornecedor de teste)
5. Clique em "Confirmar"

## Passo 5 - Teste do Sistema

### Teste 1: Registrar Abastecimento (Como Motorista)

1. Faça login como motorista@teste.com
2. Acesse **Controle Combustível > Operações > Abastecimentos**
3. Clique em "Criar"
4. Preencha:
   - Equipamento/Placa: Caminhão Betoneira (ABC1234)
   - Data e Hora: agora
   - Tipo de Medida: Odômetro
   - Odômetro: 50000
   - Litros: 100
   - Valor por Litro: 5.50
   - Motorista: João Silva
5. Clique em "Confirmar"
6. Verifique que o estoque foi reduzido automaticamente

### Teste 2: Visualizar Relatórios (Como Analista)

1. Faça login como analista@teste.com
2. Acesse **Controle Combustível > Operações > Abastecimentos**
3. Verifique que pode ver todos os abastecimentos
4. Tente editar ou criar: deve ser bloqueado
5. Acesse o Estoque: deve ter acesso apenas leitura

### Teste 3: Gestão Completa (Como Admin)

1. Faça login como admin@teste.com
2. Teste todas as funcionalidades:
   - Criar abastecimento
   - Editar abastecimento
   - Cancelar abastecimento (verifica devolução ao estoque)
   - Adicionar entrada de combustível
   - Editar estoque

## Estrutura de Arquivos do Ambiente

```
/opt/odoo/
├── odoo19/                    # Código fonte do Odoo
├── odoo19-venv/              # Ambiente virtual Python
├── custom-addons/            # Módulos customizados
│   └── controle_combustivel/ # Nosso módulo
├── filestore/                # Arquivos do Odoo
└── .odoorc                   # Configuração

/var/log/odoo/                # Logs do Odoo
```

## Arquivo de Configuração do Odoo

Exemplo de `/etc/odoo.conf`:

```ini
[options]
admin_passwd = senha_mestra_forte
db_host = localhost
db_port = 5432
db_user = odoo
db_password = False
addons_path = /opt/odoo/odoo19/addons,/opt/odoo/custom-addons
logfile = /var/log/odoo/odoo.log
log_level = info
xmlrpc_port = 8069
```

## Comandos Úteis

```bash
# Ver logs em tempo real
sudo tail -f /var/log/odoo/odoo.log

# Reiniciar Odoo
sudo systemctl restart odoo

# Ver status do Odoo
sudo systemctl status odoo

# Parar Odoo
sudo systemctl stop odoo

# Iniciar Odoo
sudo systemctl start odoo

# Habilitar Odoo no boot
sudo systemctl enable odoo

# Atualizar módulo (linha de comando)
/opt/odoo/odoo19-venv/bin/python /opt/odoo/odoo19/odoo-bin \
  -c /etc/odoo.conf -u controle_combustivel -d machadoerp_teste --stop-after-init
```

## Troubleshooting

### Módulo não aparece na lista

```bash
# 1. Verificar permissões
ls -la /opt/odoo/custom-addons/controle_combustivel

# 2. Verificar logs
sudo tail -f /var/log/odoo/odoo.log

# 3. Atualizar lista com modo desenvolvedor ativado
```

### Erro de permissão PostgreSQL

```bash
# Recriar usuário odoo no PostgreSQL
sudo su - postgres
psql
DROP USER odoo;
CREATE USER odoo WITH CREATEDB CREATEROLE SUPERUSER;
\q
exit
```

### Erro de dependência Python

```bash
# Reinstalar requirements
sudo /opt/odoo/odoo19-venv/bin/pip install -r /opt/odoo/odoo19/requirements.txt
```

## Documentação Oficial

- Odoo Documentation: https://www.odoo.com/documentation/19.0/pt_BR/
- Odoo GitHub: https://github.com/odoo/odoo
- Odoo Developer: https://www.odoo.com/documentation/19.0/developer.html

## Próximos Passos

Após instalação e configuração:

1. Testar todas as funcionalidades do módulo
2. Criar dados de demonstração
3. Exportar banco de dados para backup
4. Documentar observações e melhorias
5. Preparar entrega conforme requisitos do teste

## Observações Importantes

- **Odoo Community vs Enterprise**: Este projeto usa exclusivamente Odoo Community
- **Versão**: Odoo 19.0 (branch 19.0 do GitHub)
- **Python**: Requer Python 3.10 ou superior
- **PostgreSQL**: Requer PostgreSQL 12 ou superior
- **Memória**: Mínimo 2GB RAM para ambiente de testes

## Suporte

Para problemas na instalação:
- Consulte a documentação oficial do Odoo
- Verifique os logs em `/var/log/odoo/odoo.log`
- Teste primeiro com Docker para validar o módulo
