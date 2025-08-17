# Configurações do Agente Financeiro

# Parâmetros de referência para análise
PARAMETROS_LIQUIDEZ = {
    'liquidez_corrente_excelente': 1.5,
    'liquidez_corrente_adequado': 1.0,
    'liquidez_seca_excelente': 1.0,
    'liquidez_seca_adequado': 0.7,
    'liquidez_imediata_excelente': 0.3,
    'liquidez_imediata_adequado': 0.1
}

PARAMETROS_RENTABILIDADE = {
    'margem_liquida_excelente': 10,
    'margem_liquida_boa': 5,
    'roe_excelente': 15,
    'roe_bom': 10,
    'roe_adequado': 5,
    'roa_excelente': 10,
    'roa_bom': 5,
    'roa_adequado': 2
}

PARAMETROS_ENDIVIDAMENTO = {
    'endividamento_baixo': 30,
    'endividamento_moderado': 50,
    'endividamento_alto': 70,
    'participacao_capital_baixa': 50,
    'participacao_capital_moderada': 100,
    'participacao_capital_alta': 200
}

# Configurações de exportação
EXPORT_CONFIG = {
    'pdf_template': 'template_parecer.pdf',
    'word_template': 'template_parecer.docx',
    'excel_template': 'template_analise.xlsx'
}

# Configurações de IA (para implementação futura)
AI_CONFIG = {
    'model': 'gpt-3.5-turbo',
    'temperature': 0.7,
    'max_tokens': 1000
}
