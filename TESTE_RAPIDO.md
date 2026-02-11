# 🚀 Teste Rápido - 5 Minutos

Siga este guia para testar rapidamente o módulo antes de entregar.

## ⚡ Início Rápido

### 1. Inicie o Odoo (30 segundos)

```bash
cd /home/fabianosf/Desktop/projeto
docker compose up -d
```

Aguarde 10 segundos e acesse: http://localhost:8069

**Login**: admin
**Senha**: admin

---

### 2. Instale as Dependências (2 minutos)

#### Passo 1: Vá em **Aplicativos**
- Clique no menu superior → **Aplicativos** (ou **Apps**)

#### Passo 2: Remova o filtro
- No topo da tela, clique no **X** ao lado de "Aplicativos"

#### Passo 3: Instale o Fleet
- Digite "**fleet**" na busca
- Clique em **Instalar** no módulo "Fleet"
- Aguarde a instalação

#### Passo 4: Instale o Controle de Combustível
- Digite "**controle**" na busca
- Clique em **Instalar** no módulo "Controle de Combustível"
- Aguarde a instalação
- ✅ **Pronto!** O menu "Controle Combustível" deve aparecer no topo

---

### 3. Teste Básico (2 minutos)

#### A) Adicione Combustível ao Estoque

1. Menu: **Controle Combustível** → **Operações** → **Entradas de Combustível**
2. Clique em **Criar**
3. Preencha:
   - **Litros**: 1000
   - **Valor Unitário**: 5.50
   - **Fornecedor**: Clique em "Criar e editar", coloque "Posto Shell" e Salve
4. Clique em **Confirmar** (botão roxo no topo)
5. ✅ O estoque agora tem 1000L

#### B) Cadastre um Veículo

1. Menu: **Fleet** → **Veículos**
2. Clique em **Criar**
3. Preencha:
   - **Nome**: Caminhão 01
   - **Placa**: ABC-1234
4. Clique em **Salvar**
5. ✅ Veículo cadastrado

#### C) Registre um Abastecimento

1. Menu: **Controle Combustível** → **Operações** → **Abastecimentos**
2. Clique em **Criar**
3. Preencha:
   - **Equipamento/Placa**: Selecione "Caminhão 01"
   - **Data e Hora**: Deixe o padrão (hoje)
   - **Litros**: 100
   - **Valor por Litro**: 6.00
   - **Motorista**: Clique em "Criar e editar", coloque "João Silva" e Salve
   - **Horímetro/Odômetro**: 10000
4. Observe: O **Valor Total** aparece automaticamente: R$ 600,00
5. Clique em **Confirmar** (botão roxo no topo)
6. ✅ Abastecimento registrado e estoque reduzido para 900L

#### D) Veja o Dashboard

1. Menu: **Controle Combustível** → **Dashboard**
2. ✅ Gráficos aparecem com os dados

---

## ✅ Checklist Mínimo de Teste

Marque o que conseguiu fazer:

- [ ] Odoo iniciou sem erros
- [ ] Módulo apareceu na lista de apps
- [ ] Módulo instalou SEM ERROS
- [ ] Menu "Controle Combustível" apareceu
- [ ] Conseguiu adicionar entrada de combustível
- [ ] Estoque aumentou
- [ ] Conseguiu cadastrar veículo
- [ ] Conseguiu criar abastecimento
- [ ] Valor total calculou automaticamente
- [ ] Estoque diminuiu após confirmar
- [ ] Dashboard abre (mesmo que vazio)

## ⚠️ Se Algo Der Errado

### Erro ao instalar módulo
```bash
# Veja os logs
docker logs projeto-web-1

# Reinicie o container
docker restart projeto-web-1

# Tente novamente
```

### Módulo não aparece
```bash
# Atualizar lista de módulos
# No Odoo: Aplicativos → Menu (⋮) → Atualizar Lista de Apps
```

### Porta 8069 ocupada
```bash
# Pare outros serviços Odoo
sudo systemctl stop odoo

# Ou mude a porta no docker-compose.yml
# Linha: "8070:8069" em vez de "8069:8069"
```