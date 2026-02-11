# Módulo Controle de Combustível - Odoo 19 Community

## Descrição

Módulo desenvolvido para o Odoo 19 Community Edition que permite o gerenciamento completo de abastecimento de veículos/equipamentos e controle de estoque de combustível.

## Funcionalidades Implementadas

### 1. Gestão de Abastecimentos

- **Integração com Frota**: Integração nativa com o módulo `fleet` do Odoo para seleção de veículos/equipamentos
- **Registro Completo**:
  - Equipamento/Placa
  - Data e hora do abastecimento
  - Horímetro/Odômetro (com seleção de tipo de medida)
  - Quantidade de litros
  - Valor por litro
  - Valor total (calculado automaticamente)
  - Usuário responsável pelo registro
  - Motorista
  - Observações

- **Workflow de Estados**:
  - Rascunho: Registro inicial
  - Confirmado: Abastecimento confirmado e estoque reduzido automaticamente
  - Cancelado: Abastecimento cancelado e estoque restaurado (se já estava confirmado)

- **Validações**:
  - Quantidade de litros deve ser positiva
  - Valor por litro deve ser positivo
  - Horímetro/Odômetro não pode ser negativo
  - Verificação de estoque disponível antes de confirmar

### 2. Controle de Estoque de Combustível

- **Tanque de 6.000 Litros**: Configurado por padrão
- **Gestão Automática**:
  - Entradas de combustível aumentam o estoque
  - Abastecimentos confirmados reduzem o estoque
  - Cancelamento de operações restaura o estoque

- **Indicadores de Nível**:
  - Estoque atual em litros
  - Percentual de ocupação
  - Estado do estoque (Crítico, Baixo, Normal, Alto, Cheio)
  - Capacidade máxima
  - Estoque mínimo de segurança (500L)

- **Controle de Entradas**:
  - Registro de fornecedor
  - Nota fiscal
  - Valor unitário e total
  - Validação de capacidade máxima

### 3. Sistema de Permissões

Implementação de três níveis de acesso conforme especificado:

#### Motorista
- Registra abastecimentos
- Visualiza apenas seus próprios abastecimentos
- **NÃO pode** alterar estoque manualmente
- **NÃO pode** criar entradas de combustível
- Acesso apenas leitura ao estoque

#### Analista
- Visualiza todos os abastecimentos
- Visualiza relatórios completos
- **NÃO pode** criar ou editar registros
- Acesso apenas leitura a todos os dados

#### Administrador
- Acesso total ao módulo
- Cria e edita abastecimentos
- Gerencia estoque
- Cria entradas de combustível
- Exclui registros

### 4. Recursos Adicionais

- **Numeração Automática**: Sequências automáticas para abastecimentos e entradas
- **Filtros e Agrupamentos**: Busca por veículo, motorista, período, status
- **Somatórios**: Totalização automática de litros e valores nas listas
- **Auditoria**: Registro de usuário responsável e timestamps
- **Interface Responsiva**: Views adaptadas com kanban, tree e form

## Estrutura do Módulo

```
controle_combustivel/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── abastecimento.py
│   └── estoque_combustivel.py
├── views/
│   ├── abastecimento_views.xml
│   ├── estoque_combustivel_views.xml
│   └── menu_views.xml
├── security/
│   ├── combustivel_security.xml
│   └── ir.model.access.csv
├── data/
│   └── estoque_combustivel_data.xml
├── static/
│   └── description/
│       └── icon.png
└── README.md
```

## Dependências

- **base**: Módulo base do Odoo
- **fleet**: Módulo de gestão de frota (para integração com veículos/equipamentos)

## Instalação

### Pré-requisitos

- Odoo 19 Community Edition
- Python 3.10+
- PostgreSQL 12+

### Passos de Instalação

1. Clone ou copie o módulo para o diretório de addons do Odoo:
   ```bash
   cp -r controle_combustivel /caminho/para/odoo/addons/
   ```

2. Atualize a lista de módulos no Odoo:
   - Acesse Configurações > Aplicativos
   - Clique em "Atualizar Lista de Aplicativos"

3. Procure por "Controle de Combustível" e clique em "Instalar"

4. O módulo criará automaticamente:
   - Estoque de combustível padrão (Tanque de 6.000L)
   - Sequências para numeração automática
   - Grupos de segurança

### Configuração Inicial

1. **Adicionar Veículos/Equipamentos**:
   - Acesse Frota > Veículos
   - Cadastre os veículos/equipamentos que serão abastecidos

2. **Configurar Usuários**:
   - Acesse Configurações > Usuários
   - Atribua os grupos apropriados:
     - Controle de Combustível / Motorista
     - Controle de Combustível / Analista
     - Controle de Combustível / Administrador

3. **Configurar Estoque Inicial** (se necessário):
   - Acesse Controle Combustível > Configurações > Estoque de Combustível
   - Clique em "Adicionar Entrada" para registrar estoque inicial

## Uso do Sistema

### Registrar um Abastecimento

1. Acesse **Controle Combustível > Operações > Abastecimentos**
2. Clique em "Criar"
3. Preencha os campos:
   - Selecione o veículo/equipamento
   - Informe data e hora
   - Escolha o tipo de medida (Odômetro ou Horímetro)
   - Informe o valor da medida
   - Digite a quantidade de litros
   - Informe o valor por litro (total será calculado automaticamente)
   - Selecione o motorista
4. Clique em "Confirmar" para confirmar o abastecimento e reduzir o estoque

### Adicionar Entrada de Combustível

1. Acesse **Controle Combustível > Operações > Entradas de Combustível**
2. Clique em "Criar"
3. Preencha:
   - Data de entrada
   - Quantidade de litros
   - Valor unitário (opcional)
   - Fornecedor (opcional)
   - Nota fiscal (opcional)
4. Clique em "Confirmar" para adicionar ao estoque

### Consultar Estoque

1. Acesse **Controle Combustível > Configurações > Estoque de Combustível**
2. Visualize:
   - Estoque atual
   - Percentual de ocupação
   - Estado do estoque
   - Histórico de entradas

## Modelos de Dados

### controle.abastecimento
- `name`: Número do abastecimento
- `veiculo_id`: Veículo/Equipamento (Many2one fleet.vehicle)
- `placa`: Placa do veículo (relacionado)
- `data_hora`: Data e hora do abastecimento
- `tipo_medida`: Odômetro ou Horímetro
- `horimetro_odometro`: Valor da medição
- `litros`: Quantidade de litros
- `valor_por_litro`: Preço por litro
- `valor_total`: Valor total (computado)
- `motorista_id`: Motorista (Many2one res.partner)
- `usuario_responsavel_id`: Usuário responsável (Many2one res.users)
- `state`: Status (rascunho, confirmado, cancelado)

### controle.estoque.combustivel
- `descricao`: Descrição do tanque
- `capacidade_maxima`: Capacidade máxima em litros
- `estoque_atual`: Estoque atual em litros
- `estoque_minimo`: Estoque mínimo de segurança
- `percentual_ocupacao`: Percentual de ocupação (computado)
- `estado_estoque`: Estado atual (computado)
- `entrada_ids`: Histórico de entradas (One2many)

### controle.entrada.combustivel
- `name`: Número da entrada
- `estoque_id`: Estoque (Many2one)
- `data_entrada`: Data da entrada
- `litros`: Quantidade de litros
- `valor_unitario`: Valor por litro
- `valor_total`: Valor total (computado)
- `fornecedor_id`: Fornecedor (Many2one res.partner)
- `nota_fiscal`: Número da nota fiscal
- `state`: Status (rascunho, confirmado, cancelado)

## Melhorias Futuras Possíveis

1. **Relatórios Avançados**:
   - Consumo médio por veículo
   - Análise de custos por período
   - Gráficos de consumo
   - Previsão de próxima compra

2. **Integrações**:
   - Integração com módulo de compras (recebimento automático)
   - Integração com contabilidade
   - API para dispositivos móveis
   - Integração com bombas de abastecimento

3. **Alertas e Notificações**:
   - Alerta de estoque baixo
   - Notificação de abastecimentos fora do padrão
   - Alertas de manutenção baseados em horímetro/odômetro

4. **Controle Adicional**:
   - Múltiplos tanques
   - Diferentes tipos de combustível
   - Controle de aditivos
   - Gestão de cupons fiscais

5. **Análise de Dados**:
   - Dashboard com KPIs
   - Comparativo de consumo
   - Eficiência energética
   - ROI de veículos

## Informações Técnicas

### ORM Odoo

O módulo utiliza recursos avançados do ORM do Odoo:
- `@api.depends`: Para campos computados
- `@api.constrains`: Para validações de dados
- `@api.model`: Para métodos de modelo
- Record Rules: Para controle de acesso baseado em dados
- Campos relacionados: Para otimização de consultas

### Views XML

Implementa os principais tipos de views:
- **Tree View**: Listas com somatórios e decoradores
- **Form View**: Formulários com workflow de estados
- **Kanban View**: Cards para visualização do estoque
- **Search View**: Filtros, agrupamentos e buscas

### Security

Sistema de segurança em múltiplas camadas:
- **Groups**: Grupos de usuários com hierarquia
- **Access Rights**: Permissões por modelo (CRUD)
- **Record Rules**: Regras baseadas em dados (domain)

## Dificuldades Encontradas

1. **Herança do ORM**: Compreender a hierarquia de herança do Odoo e quando usar cada tipo
2. **Record Rules**: Configurar regras de acesso que não conflitam entre grupos
3. **Sequências**: Garantir que a numeração automática funcione corretamente
4. **Validações**: Implementar validações que previnem inconsistências no estoque
5. **Workflow**: Criar um fluxo de estados que permita cancelamento sem perda de dados

## Autor

Desenvolvido como teste prático para processo seletivo da Machado Pré-Moldados.

## Licença

LGPL-3

## Suporte

Para dúvidas ou sugestões sobre este módulo de teste, entre em contato através do e-mail fornecido no processo seletivo.
