# Controle de Combustível - Odoo 19

## 📋 Descrição

Sistema completo de controle de abastecimento e estoque de combustível para Odoo 19 Community Edition.

### Funcionalidades

- ✅ Registro de abastecimentos de veículos/equipamentos
- ✅ Controle de estoque de combustível (tanque 6.000L)
- ✅ Sistema de permissões com 3 níveis (Motorista, Analista, Administrador)
- ✅ Cálculo automático de valores totais
- ✅ Integração com módulo Fleet do Odoo
- ✅ Dashboard com gráficos analíticos
- ✅ Análise multidimensional (Pivot Tables)
- ✅ Workflow de aprovação (Rascunho → Confirmado → Cancelado)
- ✅ Controle de entradas de combustível
- ✅ Alertas de estoque baixo/crítico

## 🚀 Instalação Rápida com Docker

### Pré-requisitos
- Docker e Docker Compose instalados
- Portas 8069 e 5432 disponíveis

### Passo a Passo

1. **Inicie os containers:**
```bash
docker compose up -d
```

2. **Acesse o Odoo:**
- URL: http://localhost:8069
- Login: `admin`
- Senha: `admin`

3. **Instale as dependências:**
   - Vá em **Aplicativos** (Apps)
   - Remova o filtro "Aplicativos" (clique no X)
   - Busque por "**Fleet**" e instale

4. **Instale o módulo:**
   - Busque por "**Controle**" ou "**Combustível**"
   - Clique em **Instalar** no módulo "Controle de Combustível"

5. **Pronto!** O menu "Controle Combustível" aparecerá no topo da tela.

## 📁 Estrutura do Projeto

```
projeto/
├── controle_combustivel/          # Módulo Odoo
│   ├── models/                    # Modelos de dados
│   │   ├── abastecimento.py      # Registro de abastecimentos
│   │   ├── estoque_combustivel.py # Controle de estoque
│   │   └── dashboard.py           # Dados do dashboard
│   ├── views/                     # Interfaces
│   │   ├── abastecimento_views.xml
│   │   ├── estoque_combustivel_views.xml
│   │   ├── dashboard_views.xml
│   │   └── menu_views.xml
│   ├── security/                  # Segurança e permissões
│   │   ├── combustivel_security.xml
│   │   └── ir.model.access.csv
│   ├── data/                      # Dados iniciais
│   │   └── estoque_combustivel_data.xml
│   └── __manifest__.py            # Manifesto do módulo
├── docker-compose.yml             # Configuração Docker
├── TEXTO_EXPLICATIVO.md          # Documentação técnica detalhada
├── INSTRUCOES_INSTALACAO.md      # Instruções de instalação completas
└── README.md                      # Este arquivo

Scripts auxiliares:
├── iniciar.sh                     # Inicia os containers
├── parar.sh                       # Para os containers
├── reiniciar.sh                   # Reinicia os containers
└── logs.sh                        # Mostra logs do Odoo
```

## 🎯 Uso Rápido

### 1. Cadastrar um Veículo
- Menu: **Fleet** → **Veículos** → **Criar**
- Preencha: Nome do veículo e Placa

### 2. Adicionar Combustível ao Estoque
- Menu: **Controle Combustível** → **Operações** → **Entradas de Combustível** → **Criar**
- Preencha: Litros, Valor, Fornecedor
- Clique em **Confirmar**

### 3. Registrar Abastecimento
- Menu: **Controle Combustível** → **Operações** → **Abastecimentos** → **Criar**
- Preencha: Veículo, Data/Hora, Litros, Valor por Litro, Motorista
- Clique em **Confirmar**
- O estoque será reduzido automaticamente

### 4. Visualizar Dashboard
- Menu: **Controle Combustível** → **Dashboard**
- Veja gráficos de consumo por veículo, motorista e evolução temporal

### 5. Análises Avançadas
- Menu: **Controle Combustível** → **Relatórios**
- Escolha entre: Consumo por Veículo, Evolução, Por Motorista, Análise Detalhada

## 👥 Perfis de Usuário

### Motorista
- ✅ Criar e editar abastecimentos
- ✅ Visualizar estoque
- ❌ Não pode excluir registros

### Analista
- ✅ Visualizar todos os dados
- ✅ Acessar relatórios e dashboard
- ❌ Não pode criar ou modificar registros

### Administrador
- ✅ Acesso total
- ✅ Gerenciar estoque
- ✅ Configurar sistema
- ✅ Criar/editar/excluir qualquer registro

## 🔧 Comandos Úteis

```bash
# Iniciar o Odoo
docker compose up -d

# Parar o Odoo
docker compose down

# Ver logs em tempo real
docker compose logs -f web

# Reiniciar apenas o Odoo (sem o banco)
docker restart projeto-web-1

# Acessar o shell do container
docker exec -it projeto-web-1 bash

# Backup do banco de dados (dentro do container)
docker exec projeto-db-1 pg_dump -U odoo odoo > backup.sql
```

## 📊 Recursos do Dashboard

- **Consumo por Veículo**: Gráfico de barras com total de litros por veículo
- **Evolução do Consumo**: Gráfico de linha mostrando consumo ao longo do tempo
- **Consumo por Motorista**: Gráfico de pizza com distribuição por motorista
- **Análise Detalhada**: Tabela dinâmica (pivot) para análise multidimensional

## 🔒 Segurança

- Sistema de grupos e permissões integrado ao Odoo
- Controle de acesso por perfil
- Auditoria de alterações (campos create_date, write_date automáticos)
- Usuário responsável registrado em cada operação

## 🗄️ Banco de Dados

- PostgreSQL 15
- Database: `odoo`
- User: `odoo`
- Password: `odoo`
- Port: 5432 (interno ao Docker)

## 📝 Fluxo de Trabalho

### Abastecimento
1. **Rascunho**: Estado inicial, pode ser editado
2. **Confirmado**: Valida estoque e reduz a quantidade disponível
3. **Cancelado**: Devolve combustível ao estoque (se estava confirmado)

### Entrada de Combustível
1. **Rascunho**: Estado inicial, pode ser editado
2. **Confirmado**: Adiciona combustível ao estoque
3. **Cancelado**: Remove combustível do estoque (se estava confirmado)

## ⚠️ Validações Implementadas

- ✅ Quantidade de litros deve ser maior que zero
- ✅ Valor por litro deve ser maior que zero
- ✅ Verificação de estoque suficiente antes de confirmar abastecimento
- ✅ Horímetro/Odômetro não pode ser negativo
- ✅ Capacidade máxima do tanque (6.000L)
- ✅ Alertas de estoque baixo/crítico

## 📚 Documentação Adicional

- **TEXTO_EXPLICATIVO.md**: Documentação técnica completa do módulo
- **INSTRUCOES_INSTALACAO.md**: Guia detalhado de instalação (local e Docker)

## 🛠️ Tecnologias

- Odoo 19.0 Community Edition
- Python 3.10+
- PostgreSQL 15
- Docker & Docker Compose
- XML (Views)
- JavaScript (QWeb Templates)

## 📦 Dependências do Módulo

- `base`: Módulo base do Odoo
- `fleet`: Gestão de veículos/equipamentos

## 🐛 Troubleshooting

### Módulo não aparece na lista
- Verifique se os containers estão rodando: `docker ps`
- Reinicie o Odoo: `docker restart projeto-web-1`
- Verifique os logs: `docker logs projeto-web-1`

### Erro ao instalar
- Certifique-se de que o módulo **Fleet** está instalado primeiro
- Verifique se não há erros nos logs do container
- Tente atualizar a lista de apps: Aplicativos → Menu (3 pontos) → Atualizar Lista de Apps

### Porta 8069 já em uso
- Pare outros serviços Odoo rodando
- Ou altere a porta no `docker-compose.yml` (linha `ports: "8070:8069"`)

## 👨‍💻 Desenvolvimento

### Estrutura do Código

**Models (Python)**
- Herança de `models.Model`
- Computed fields com `@api.depends`
- Constraints com `@api.constrains`
- Métodos de ação (action_confirmar, action_cancelar)

**Views (XML)**
- List views (antigas tree views)
- Form views com header e statusbar
- Kanban views para visualização em cards
- Graph views (bar, line, pie)
- Pivot views para análise multidimensional
- Search views com filtros e agrupamentos

**Security**
- Groups definidos em XML
- Access rights em CSV
- Record rules (se necessário)

## 📋 Checklist de Entrega

- ✅ Módulo completo e funcional
- ✅ Documentação técnica (TEXTO_EXPLICATIVO.md)
- ✅ Instruções de instalação (INSTRUCOES_INSTALACAO.md)
- ✅ Docker configurado
- ✅ README com guia rápido
- ✅ Scripts auxiliares
- ✅ Sistema de permissões implementado
- ✅ Dashboard com gráficos
- ✅ Testes básicos realizados

## 📞 Suporte

Para dúvidas sobre o teste técnico, entre em contato com Fabiano Freitas

---

**Desenvolvido para**: Teste Prático - Fabiano Freitas
**Versão**: 19.0.1.0.0
**Data**: Fevereiro 2026
**Licença**: LGPL-3
