# ✅ Checklist de Testes e Entrega

## 📋 Antes de Entregar

### 1. Instalação do Módulo

- [ ] Containers Docker rodando (`docker ps`)
- [ ] Odoo acessível em http://localhost:8069
- [ ] Módulo Fleet instalado
- [ ] Módulo Controle de Combustível instalado SEM ERROS

### 2. Testes Funcionais Básicos

#### 2.1 Estoque de Combustível
- [ ] Acessar: Controle Combustível → Configurações → Estoque de Combustível
- [ ] Verificar se o tanque de 6.000L foi criado automaticamente
- [ ] Estoque inicial deve estar em 0L

#### 2.2 Entrada de Combustível
- [ ] Acessar: Controle Combustível → Operações → Entradas de Combustível → Criar
- [ ] Preencher: 1000 litros, R$ 5,50/litro, Fornecedor (criar um contato)
- [ ] Confirmar entrada
- [ ] Verificar se o estoque aumentou para 1000L

#### 2.3 Cadastro de Veículo
- [ ] Acessar: Fleet → Veículos → Criar
- [ ] Preencher: Nome "Caminhão 01", Placa "ABC-1234"
- [ ] Salvar

#### 2.4 Cadastro de Motorista
- [ ] Acessar: Contatos → Criar
- [ ] Preencher: Nome "João Silva", Tipo "Individual"
- [ ] Salvar

#### 2.5 Registro de Abastecimento
- [ ] Acessar: Controle Combustível → Operações → Abastecimentos → Criar
- [ ] Preencher:
  - Veículo: Caminhão 01
  - Data/Hora: Hoje
  - Litros: 100
  - Valor por Litro: R$ 6,00
  - Motorista: João Silva
  - Horímetro/Odômetro: 10000
- [ ] Verificar se o Valor Total foi calculado automaticamente (R$ 600,00)
- [ ] Confirmar abastecimento
- [ ] Verificar se o estoque diminuiu para 900L

#### 2.6 Workflow de Cancelamento
- [ ] Criar outro abastecimento de 50L
- [ ] Confirmar
- [ ] Cancelar o abastecimento
- [ ] Verificar se os 50L voltaram ao estoque

#### 2.7 Dashboard e Gráficos
- [ ] Acessar: Controle Combustível → Dashboard
- [ ] Verificar se os gráficos aparecem (mesmo sem dados, deve mostrar a tela)
- [ ] Acessar: Controle Combustível → Relatórios → Consumo por Veículo
- [ ] Verificar se o gráfico mostra o consumo do Caminhão 01
- [ ] Acessar: Análise Detalhada
- [ ] Verificar se a pivot table funciona

#### 2.8 Permissões
- [ ] Criar usuário teste com perfil "Motorista"
- [ ] Logar com esse usuário
- [ ] Verificar se consegue criar abastecimento
- [ ] Verificar se NÃO consegue deletar abastecimento

### 3. Documentação

- [ ] README.md existe e está completo
- [ ] TEXTO_EXPLICATIVO.md existe e está completo
- [ ] INSTRUCOES_INSTALACAO.md existe e está completo
- [ ] CHECKLIST_ENTREGA.md (este arquivo)

### 4. Arquivos Docker

- [ ] docker-compose.yml presente
- [ ] iniciar.sh executável (`chmod +x iniciar.sh`)
- [ ] parar.sh executável
- [ ] reiniciar.sh executável
- [ ] logs.sh executável

### 5. Estrutura do Módulo

```
controle_combustivel/
├── __init__.py ✓
├── __manifest__.py ✓
├── models/
│   ├── __init__.py ✓
│   ├── abastecimento.py ✓
│   ├── estoque_combustivel.py ✓
│   └── dashboard.py ✓
├── views/
│   ├── abastecimento_views.xml ✓
│   ├── estoque_combustivel_views.xml ✓
│   ├── dashboard_views.xml ✓
│   └── menu_views.xml ✓
├── security/
│   ├── combustivel_security.xml ✓
│   └── ir.model.access.csv ✓
├── data/
│   └── estoque_combustivel_data.xml ✓
└── static/
    └── description/
        └── icon.png ✓
```

### 6. Validações Implementadas

- [ ] Não permite litros negativos ou zero
- [ ] Não permite valor por litro negativo ou zero
- [ ] Não permite abastecimento sem estoque suficiente
- [ ] Calcula valor total automaticamente
- [ ] Atualiza estoque ao confirmar/cancelar

### 7. Recursos Implementados

#### Obrigatórios (do teste)
- [ ] Registro de abastecimentos ✓
- [ ] Controle de estoque (6.000L) ✓
- [ ] 3 perfis de usuário ✓
- [ ] Integração com veículos ✓
- [ ] Cálculo automático de valores ✓

#### Extra (diferencial)
- [ ] Dashboard com gráficos ✓
- [ ] Análise pivot ✓
- [ ] Controle de entradas de combustível ✓
- [ ] Workflow de aprovação ✓
- [ ] Alertas de estoque ✓
- [ ] Kanban views ✓

## 📦 Preparação para Entrega

### 8. Limpeza

- [ ] Remover arquivos desnecessários:
```bash
cd /home/fabianosf/Desktop/projeto
find . -name "*.pyc" -delete
find . -name "__pycache__" -delete
find . -name ".DS_Store" -delete
```

- [ ] Parar containers:
```bash
docker compose down
```

- [ ] Remover volumes se quiser (OPCIONAL - remove dados):
```bash
docker compose down -v
```

### 9. Criar ZIP para Entrega

```bash
cd /home/fabianosf/Desktop
zip -r controle_combustivel_teste.zip projeto/ \
  -x "projeto/.git/*" \
  -x "projeto/__pycache__/*" \
  -x "projeto/*/__pycache__/*" \
  -x "projeto/*.pyc" \
  -x "projeto/.vscode/*" \
  -x "projeto/.idea/*"
```

### 10. Conteúdo do ZIP

O ZIP deve conter:
```
projeto/
├── controle_combustivel/        # Módulo completo
├── docker-compose.yml           # Docker config
├── README.md                    # Guia rápido
├── TEXTO_EXPLICATIVO.md         # Documentação técnica
├── INSTRUCOES_INSTALACAO.md     # Instruções detalhadas
├── CHECKLIST_ENTREGA.md         # Este checklist
├── iniciar.sh                   # Scripts auxiliares
├── parar.sh
├── reiniciar.sh
└── logs.sh
```

### 11. Verificação Final

- [ ] ZIP criado com menos de 50MB
- [ ] Testou extrair o ZIP em outro local
- [ ] Testou rodar `docker compose up -d` no ZIP extraído
- [ ] Módulo aparece na lista de apps

## 🎯 Critérios de Avaliação (do teste)

### Funcionalidades (peso alto)
- [ ] Sistema registra abastecimentos corretamente
- [ ] Controle de estoque funciona
- [ ] Permissões estão implementadas
- [ ] Integração com veículos funciona

### Código (peso médio)
- [ ] Código organizado e legível
- [ ] Boas práticas Python/Odoo
- [ ] Comentários em pontos importantes
- [ ] Validações implementadas

### Documentação (peso médio)
- [ ] TEXTO_EXPLICATIVO.md completo e claro
- [ ] Instruções de instalação funcionam
- [ ] Código comentado adequadamente

### Extra/Diferencial (peso baixo)
- [ ] Dashboard implementado
- [ ] Interface amigável
- [ ] Recursos extras
- [ ] Docker funcionando

## 📝 Observações Importantes

1. **Teste TUDO antes de enviar**
   - Instale em um ambiente limpo
   - Siga o README do zero
   - Garanta que funciona

2. **Documentação é CRUCIAL**
   - TEXTO_EXPLICATIVO.md é obrigatório
   - Explique suas decisões técnicas
   - Seja claro e objetivo

3. **Não envie com erros**
   - Melhor um módulo simples funcionando
   - Do que um complexo com bugs

4. **Prazo**
   - Verifique o prazo de entrega
   - Envie com antecedência
   - Guarde comprovante de envio

## ✉️ Envio

Quando estiver tudo pronto:

1. [ ] Criar o ZIP final
2. [ ] Renomear para: `SEU_NOME_ControleCombustivel.zip`
3. [ ] Enviar conforme instruções do teste
4. [ ] Guardar cópia de segurança

---

**Data do Teste**: ___/___/______
**Testado por**: ________________
**Status**: [ ] Pronto para Entrega

**Boa sorte! 🚀**
