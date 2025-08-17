# Agente Especialista em Economia e Análise de Balanços

Este projeto foi desenvolvido para criar um agente especialista em análise financeira de empresas listadas na bolsa.

## Funcionalidades Implementadas

✅ **Entrada de Dados**
- Upload de planilhas Excel/CSV
- Inserção manual de dados financeiros
- Validação automática dos dados

✅ **Cálculo de Indicadores Financeiros**
- Indicadores de Liquidez (Corrente, Seca, Imediata)
- Indicadores de Rentabilidade (Margem Líquida, ROE, ROA)
- Indicadores de Alavancagem (Endividamento, Participação Capital Terceiros)

✅ **Análises Financeiras**
- Análise Vertical (composição patrimonial)
- Análise Horizontal (evolução temporal)
- Visualizações gráficas interativas

✅ **Geração de Pareceres**
- Parecer técnico automático
- Identificação de ressalvas
- Pontos positivos destacados
- Área de edição manual dos textos

✅ **Interface Interativa**
- Interface Streamlit responsiva
- Navegação por abas
- Visualizações dinâmicas
- Edição de textos em tempo real

## Próximas Implementações

🔄 **Exportação de Relatórios**
- PDF profissional
- Documento Word
- Planilha Excel

🔄 **Integração com IA**
- Segunda opinião automática
- Análise de tendências
- Sugestões de melhorias

## Estrutura do Projeto

```
agente_financeiro/
├── app.py                 # Interface principal Streamlit
├── finance_utils.py       # Cálculos financeiros e indicadores
├── parecer_utils.py       # Geração de pareceres e notas
├── config.py             # Configurações e parâmetros
├── requirements.txt      # Dependências
├── data/                # Planilhas de exemplo
│   └── exemplo_balanco.csv
└── README.md            # Documentação
```

## Como Usar

1. **Instalação das dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Executar a aplicação:**
   ```bash
   streamlit run app.py
   ```

3. **Usar a interface:**
   - Faça upload de uma planilha ou use os dados de exemplo
   - Navegue pelas abas para ver indicadores, análises e parecer
   - Edite o parecer conforme necessário
   - Exporte o relatório final

## Tecnologias Utilizadas

- **Streamlit**: Interface web interativa
- **Pandas**: Manipulação e análise de dados
- **Plotly**: Visualizações gráficas
- **OpenPyXL**: Leitura de arquivos Excel
- **NumPy**: Cálculos numéricos

## Parâmetros de Análise

O sistema utiliza parâmetros de mercado para classificar os indicadores:

- **Liquidez Corrente**: ≥1,0 (adequado), ≥1,5 (excelente)
- **Margem Líquida**: ≥5% (boa), ≥10% (excelente)
- **ROE**: ≥10% (bom), ≥15% (excelente)
- **Endividamento**: ≤30% (baixo), ≤50% (moderado)
