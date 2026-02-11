### PASSO 1: Acesse o Odoo

1. Abra o navegador
2. Acesse: **http://localhost:8069**
3. Faça login com sua senha de admin

---

### PASSO 2: Instale o módulo Fleet (dependência)

1. Clique em **Aplicativos** (Apps) no menu superior
2. **IMPORTANTE**: Clique no **X** ao lado de "Aplicativos" para remover o filtro
3. Na barra de busca, digite: **fleet**
4. Encontre o módulo "**Fleet**" (Gestão de Frotas)
5. Clique em **Instalar**
6. ⏳ Aguarde a instalação (pode demorar 20-30 segundos)
7. ✅ O módulo Fleet deve aparecer instalado

---

### PASSO 3: Instale o Controle de Combustível

1. Ainda em **Aplicativos**, busque: **controle** ou **combustível**
2. Você deve ver: **"Controle de Combustível"**
   - Descrição: "Módulo para controle de abastecimento e estoque de combustível"
   - Autor: Teste Prático - Machado Pré-Moldados
3. Clique em **Instalar**
4. ⏳ Aguarde a instalação (pode demorar 30-60 segundos)
5. **SE DER ERRO**: Copie o erro completo e me mande

---

### PASSO 5: Verifique se funcionou

1. Após a instalação, você deve ver no menu superior:
   - **Controle Combustível** (novo menu!)
2. Clique em **Controle Combustível**
3. Deve aparecer opções:
   - Dashboard
   - Operações (Abastecimentos, Entradas de Combustível)
   - Relatórios
   - Configurações
4. ✅ **FUNCIONOU!** O módulo está instalado!

---

## 🧪 TESTE RÁPIDO (2 minutos):

Depois de instalar, faça um teste rápido:

### A) Verificar Estoque Inicial

1. **Controle Combustível** → **Configurações** → **Estoque de Combustível**
2. Deve mostrar: "**Tanque Principal de Combustível**"
3. Capacidade: **6.000L**
4. Estoque Atual: **0L**
5. ✅ Estoque criado automaticamente!

### B) Adicionar Combustível

1. **Controle Combustível** → **Operações** → **Entradas de Combustível** → **Criar**
2. Preencha:
   - Litros: **1000**
   - Valor Unitário: **5.50**
   - Fornecedor: Crie um contato "Posto Shell"
3. Clique em **Confirmar** (botão roxo no topo)
4. Volte ao Estoque e veja: **1.000L**
5. ✅ Funciona!

### C) Criar Abastecimento

1. Primeiro, cadastre um veículo:
   - **Fleet** → **Veículos** → **Criar**
   - Nome: Caminhão 01, Placa: ABC-1234

2. Depois, crie o abastecimento:
   - **Controle Combustível** → **Operações** → **Abastecimentos** → **Criar**
   - Equipamento: Caminhão 01
   - Litros: **100**
   - Valor por Litro: **6.00**
   - Motorista: Crie "João Silva"
   - Horímetro: 10000

3. Observe: **Valor Total = R$ 600,00** (calculado automaticamente!)
4. Clique em **Confirmar**
5. Volte ao Estoque: agora tem **900L** (1000 - 100)
6. ✅ **TUDO FUNCIONANDO!**

---

## 📊 Ver o Dashboard

1. **Controle Combustível** → **Dashboard**
2. Deve mostrar gráficos (vazios se não tiver dados ainda)
3. **Controle Combustível** → **Relatórios** → **Consumo por Veículo**
4. Deve mostrar o gráfico com os dados do Caminhão 01

✅ **MÓDULO COMPLETO E FUNCIONAL!**

---

## ❌ SE DER ERRO:

### Erro ao instalar o módulo:

1. **Copie a mensagem de erro completa**
2. Verifique os logs:
   ```bash
   docker logs projeto-web-1 | tail -50
   ```
3. **Me envie o erro** para eu corrigir

### Módulo não aparece na lista:

```bash
# Reinicie o Odoo
docker restart projeto-web-1

# Aguarde 10 segundos e tente novamente
```

### Senha do admin esquecida:

```bash
# Resetar senha do admin para "admin123"
docker exec -it projeto-db-1 psql -U odoo -d database-odoo -c \
  "UPDATE res_users SET password='admin123' WHERE login='admin';"
```

---

## ✅ DEPOIS DE INSTALAR E TESTAR:

1. ✅ Marque no **CHECKLIST_ENTREGA.md**
2. ✅ Leia o **README.md** para entender tudo
3. ✅ Prepare o ZIP para entrega:

```bash
cd /home/fabianosf/Desktop
zip -r controle_combustivel_fabiano.zip projeto/ \
  -x "projeto/.git/*" \
  -x "projeto/*/__pycache__/*" \
  -x "projeto/*.pyc"
```

