# 📁 Modelos de Importação - Agente Financeiro

Esta pasta contém modelos pré-formatados para facilitar a importação de dados no sistema.

## 📊 Arquivos Disponíveis

### 🎯 **Modelos Principais**
- **`modelo_completo_analise_financeira.xlsx`** - Arquivo completo com 3 abas:
  - ✅ Balanço Patrimonial
  - ✅ DRE (Demonstração do Resultado)
  - ✅ Instruções detalhadas

### 🏦 **Modelos Individuais**
- **`modelo_balanco_patrimonial.xlsx`** - Apenas Balanço Patrimonial
- **`modelo_dre.xlsx`** - Apenas DRE
- **`modelo_balanco_patrimonial.csv`** - Formato CSV para Balanço
- **`modelo_dre.csv`** - Formato CSV para DRE

## 🚀 Como Usar

### 1️⃣ **Baixar o Modelo**
```
Recomendado: modelo_completo_analise_financeira.xlsx
```

### 2️⃣ **Preencher os Dados**
- **Balanço Patrimonial**: Todos os valores em reais (sem vírgulas)
- **DRE**: Receitas positivas, custos/despesas NEGATIVOS

### 3️⃣ **Exemplos de Preenchimento**
```
✅ Correto:
Receita Bruta: 5000000 (R$ 5.000.000)
Custo dos Produtos: -2700000 (R$ -2.700.000)

❌ Incorreto:
Receita Bruta: R$ 5.000.000
Custo dos Produtos: 2.700.000 (sem o sinal negativo)
```

### 4️⃣ **Upload no Sistema**
1. Acesse a aba "📊 Dados" no sistema
2. Faça upload do arquivo preenchido
3. Selecione a aba correspondente (Balanço ou DRE)

## 📋 Estrutura dos Modelos

### 🏛️ **Balanço Patrimonial**
```
ATIVO CIRCULANTE
├── Caixa e Equivalentes
├── Aplicações Financeiras  
├── Contas a Receber
├── Estoques
└── Outros Ativos

ATIVO NÃO CIRCULANTE
├── Realizável a Longo Prazo
├── Investimentos
├── Imobilizado
└── Intangível

PASSIVO CIRCULANTE
├── Fornecedores
├── Empréstimos
├── Obrigações Trabalhistas
└── Obrigações Tributárias

PASSIVO NÃO CIRCULANTE
├── Empréstimos LP
├── Provisões
└── Outras Obrigações

PATRIMÔNIO LÍQUIDO
├── Capital Social
├── Reservas
└── Lucros Acumulados
```

### 📈 **DRE - Demonstração do Resultado**
```
RECEITAS
├── Receita Bruta (+)
└── Deduções (-)

CUSTOS E DESPESAS
├── CPV - Custo dos Produtos Vendidos (-)
├── Despesas Operacionais (-)
├── Despesas Financeiras (-)
└── Impostos (-)

RESULTADOS
├── LUCRO BRUTO
├── EBITDA  
├── EBIT
└── LUCRO LÍQUIDO
```

## ⚠️ Regras Importantes

### ✅ **Fazer**
- Use apenas números (ex: 1500000)
- Mantenha os nomes das contas principais
- Coloque valores negativos para custos/despesas na DRE
- Preencha pelo menos as contas obrigatórias

### ❌ **Não Fazer**
- Não use formatação de moeda (R$, vírgulas, pontos)
- Não altere a estrutura básica das contas
- Não deixe células em branco para contas principais
- Não use valores positivos para custos na DRE

## 📞 Contas Obrigatórias

### **Balanço Patrimonial:**
- ✅ ATIVO TOTAL
- ✅ PASSIVO CIRCULANTE  
- ✅ PATRIMÔNIO LÍQUIDO

### **DRE:**
- ✅ RECEITA LÍQUIDA
- ✅ LUCRO BRUTO
- ✅ LUCRO LÍQUIDO

## 💡 Dicas Profissionais

1. **Consistência**: Mantenha o mesmo período para todos os dados
2. **Precisão**: Confira se os totais batem (Ativo = Passivo + PL)
3. **Comparabilidade**: Use a mesma moeda e unidade (reais)
4. **Documentação**: Anote as fontes dos dados para auditoria

## 🔄 Atualizações

Estes modelos são atualizados regularmente para incluir novas funcionalidades do sistema. Sempre baixe a versão mais recente antes de usar.

---
*Desenvolvido para o Agente Especialista em Análise Financeira Corporativa*
