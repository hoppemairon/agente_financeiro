# Agente Especialista em Economia e Análise de Balanços

Este projeto utiliza Streamlit para criar uma interface interativa que permite:
- Upload de planilhas ou inserção manual de dados financeiros
- Cálculo de indicadores financeiros (liquidez, rentabilidade, alavancagem, crescimento)
- Análise vertical e horizontal dos balanços
- Geração automática de pareceres e notas explicativas, incluindo ressalvas
- Edição manual dos textos gerados pelo sistema
- (Futuro) Segunda opinião via IA

## Como executar
1. Instale as dependências: `pip install -r requirements.txt`
2. Execute o app: `streamlit run app.py`

## Estrutura do projeto
- `app.py`: Interface principal Streamlit
- `finance_utils.py`: Funções de cálculo de indicadores e análises
- `parecer_utils.py`: Geração e edição de pareceres/notas
- `requirements.txt`: Dependências do projeto
- `data/`: Pasta para planilhas de exemplo
