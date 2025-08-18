# 🏦 Agente Especialista em Análise Financeira Corporativa

Sistema completo de análise financeira para empresas listadas em bolsa, com capacidades de análise integrada de Balanço Patrimonial e DRE.

## 🚀 Funcionalidades Principais

### ✅ **Análise Financeira Completa**
- 📊 **Balanço Patrimonial**: Análise vertical, horizontal e indicadores tradicionais
- 🎯 **DRE**: Processamento completo da Demonstração do Resultado do Exercício
- ⚡ **Indicadores Avançados**: Métricas corporativas de alto nível
- 🏭 **Benchmarking Setorial**: Comparação com 9 setores industriais
- 📝 **Pareceres Técnicos**: Análise especializada editável
- 🏢 **Relatórios Executivos**: Formato corporativo profissional

### 📁 **Modelos de Importação Inclusos**
- **`modelo_completo_analise_financeira.xlsx`** - Arquivo completo com instruções
- **`modelo_balanco_patrimonial.xlsx`** - Modelo específico para Balanço
- **`modelo_dre.xlsx`** - Modelo específico para DRE
- Formatos CSV também disponíveis

## 🎯 Como Usar

### 1️⃣ **Instalação**
```bash
pip install -r requirements.txt
```

### 2️⃣ **Executar o Sistema**
```bash
streamlit run app.py
```

### 3️⃣ **Importar Dados**
1. Baixe os modelos da pasta `data/`
2. Preencha com seus dados financeiros
3. Faça upload na aba "📊 Dados"
4. Navegue pelas análises nas demais abas

## 📊 Interface do Sistema

O sistema possui **8 abas principais**:

1. **📊 Dados** - Upload de Balanço e DRE
2. **📈 Indicadores Básicos** - Liquidez, rentabilidade, alavancagem
3. **🎯 Análise DRE** - Margens, EBITDA, cobertura de juros
4. **⚡ Indicadores Avançados** - ROE, ROA, ROIC, ciclo financeiro
5. **🏭 Benchmarking Setorial** - Comparação com padrões da indústria
6. **📝 Parecer Técnico** - Análise especializada editável
7. **🏢 Relatório Executivo** - Relatório corporativo profissional
8. **📋 Exportação** - Funcionalidades de export (em desenvolvimento)

## 🏗️ Estrutura do Projeto

```
agente_financeiro/
├── app.py                          # Interface principal Streamlit
├── finance_utils.py                # Indicadores financeiros básicos
├── parecer_utils.py               # Geração de pareceres
├── template_relatorio.py          # Relatórios corporativos
├── dre_analysis.py                # Análise completa da DRE
├── indicadores_avancados.py       # Indicadores corporativos avançados
├── analise_setorial.py            # Benchmarking setorial
├── criar_modelos.py               # Gerador de modelos Excel
├── config.py                      # Configurações do sistema
├── requirements.txt               # Dependências
├── data/                          # Modelos e exemplos
│   ├── modelo_completo_analise_financeira.xlsx
│   ├── modelo_balanco_patrimonial.xlsx
│   ├── modelo_dre.xlsx
│   ├── modelo_balanco_patrimonial.csv
│   ├── modelo_dre.csv
│   └── README.md                  # Instruções dos modelos
└── README.md                      # Este arquivo
```
