from datetime import datetime
import pandas as pd

def gerar_parecer_completo(indicadores, vertical, horizontal, empresa, periodo, setor=None):
    """
    Gera parecer técnico completo com base nos indicadores calculados
    """
    
    # Extrair valores dos indicadores
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    roe = indicadores['rentabilidade']['Valor (%)'].iloc[1]
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    
    # Identificar ressalvas e pontos positivos
    ressalvas = identificar_ressalvas(indicadores, setor)
    pontos_positivos = identificar_pontos_positivos(indicadores, setor)
    
    # Gerar parecer principal
    parecer = gerar_parecer_principal(empresa, periodo, indicadores, ressalvas, pontos_positivos, setor)
    
    # Gerar notas explicativas
    notas = gerar_notas_explicativas(indicadores, vertical, horizontal, setor)
    
    return {
        'parecer': parecer,
        'notas': notas,
        'ressalvas': ressalvas,
        'pontos_positivos': pontos_positivos
    }

def gerar_parecer_principal(empresa, periodo, indicadores, ressalvas, pontos_positivos, setor=None):
    """
    Gera o texto principal do parecer com análise robusta de cada indicador
    """
    
    # Extrair valores dos indicadores
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    liquidez_seca = indicadores['liquidez']['Valor'].iloc[1]
    liquidez_imediata = indicadores['liquidez']['Valor'].iloc[2]
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    roe = indicadores['rentabilidade']['Valor (%)'].iloc[1]
    roa = indicadores['rentabilidade']['Valor (%)'].iloc[2]
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    participacao_capital = indicadores['alavancagem']['Valor (%)'].iloc[1]
    
    # Classificação geral da situação financeira
    situacao_geral = classificar_situacao_geral(indicadores)
    
    # Gerar pareceres específicos para cada indicador
    parecer_liquidez = gerar_parecer_liquidez(liquidez_corrente, liquidez_seca, liquidez_imediata)
    parecer_rentabilidade = gerar_parecer_rentabilidade(margem_liquida, roe, roa)
    parecer_endividamento = gerar_parecer_endividamento(endividamento, participacao_capital)
    
    parecer = f"""PARECER TÉCNICO - ANÁLISE FINANCEIRA DETALHADA

═══════════════════════════════════════════════════════════════
IDENTIFICAÇÃO
═══════════════════════════════════════════════════════════════

Empresa Analisada: {empresa}
Período de Referência: {periodo}
Data de Análise: {datetime.now().strftime('%d/%m/%Y às %H:%M')}
Analista Responsável: Sistema Especialista em Análise Financeira

═══════════════════════════════════════════════════════════════
RESUMO EXECUTIVO
═══════════════════════════════════════════════════════════════

Com base na análise criteriosa das demonstrações financeiras da {empresa}, referente ao exercício de {periodo}, foi realizada uma avaliação abrangente dos principais indicadores econômico-financeiros, utilizando metodologias consagradas pela literatura especializada e benchmarks setoriais.

CLASSIFICAÇÃO GERAL: {situacao_geral}

A presente análise contempla três dimensões fundamentais da saúde financeira corporativa:
• Capacidade de Liquidez e Solvência de Curto Prazo
• Performance de Rentabilidade e Geração de Valor
• Estrutura de Capital e Alavancagem Financeira

═══════════════════════════════════════════════════════════════
ANÁLISE DE LIQUIDEZ E SOLVÊNCIA
═══════════════════════════════════════════════════════════════

{parecer_liquidez}

═══════════════════════════════════════════════════════════════
ANÁLISE DE RENTABILIDADE E PERFORMANCE
═══════════════════════════════════════════════════════════════

{parecer_rentabilidade}

═══════════════════════════════════════════════════════════════
ANÁLISE DE ESTRUTURA DE CAPITAL
═══════════════════════════════════════════════════════════════

{parecer_endividamento}

═══════════════════════════════════════════════════════════════
CONSIDERAÇÕES FINAIS E RECOMENDAÇÕES
═══════════════════════════════════════════════════════════════

{gerar_consideracoes_finais(situacao_geral, indicadores)}

{gerar_recomendacoes_estrategicas(situacao_geral, indicadores)}

═══════════════════════════════════════════════════════════════
DISCLAIMER
═══════════════════════════════════════════════════════════════

Esta análise baseia-se exclusivamente nas informações fornecidas e presume a veracidade e completude dos dados financeiros apresentados. Recomenda-se a validação dos resultados por profissional habilitado e a consideração de fatores qualitativos e setoriais não contemplados neste parecer automatizado.
"""
    
    return parecer

def gerar_notas_explicativas(indicadores, vertical, horizontal, setor=None):
    """
    Gera notas explicativas detalhadas
    """
    
    notas = """NOTAS EXPLICATIVAS:

1. METODOLOGIA DE ANÁLISE:
   - Os indicadores foram calculados com base nas demonstrações financeiras fornecidas
   - Utilizou-se análise vertical para composição patrimonial
   - Análise horizontal para evolução temporal (quando dados disponíveis)

2. INDICADORES DE LIQUIDEZ:
   - Liquidez Corrente: Ativo Circulante / Passivo Circulante
   - Liquidez Seca: (Ativo Circulante - Estoque) / Passivo Circulante
   - Liquidez Imediata: Disponibilidades / Passivo Circulante

3. INDICADORES DE RENTABILIDADE:
   - Margem Líquida: (Lucro Líquido / Receita Líquida) × 100
   - ROE: (Lucro Líquido / Patrimônio Líquido) × 100
   - ROA: (Lucro Líquido / Ativo Total) × 100

4. INDICADORES DE ENDIVIDAMENTO:
   - Endividamento Total: (Passivo Total / Ativo Total) × 100
   - Participação Capital Terceiros: (Passivo Total / Patrimônio Líquido) × 100

5. PARÂMETROS DE REFERÊNCIA:
   - Liquidez Corrente ideal: ≥ 1,0
   - Margem Líquida satisfatória: ≥ 5%
   - ROE adequado: ≥ 10%
   - Endividamento moderado: ≤ 50%
"""
    
    return notas

def identificar_ressalvas(indicadores, setor=None):
    """
    Identifica pontos de atenção nos indicadores
    """
    ressalvas = []
    
    # Verificar liquidez
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    
    # Thresholds específicos para agricultura
    if setor == 'agricultura':
        if liquidez_corrente < 1.2:
            ressalvas.append(f"Liquidez corrente abaixo do ideal para agronegócio ({liquidez_corrente:.2f}) - Setor demanda maior capital de giro devido à sazonalidade")
    else:
        if liquidez_corrente < 1.0:
            ressalvas.append(f"Liquidez corrente abaixo de 1,0 ({liquidez_corrente:.2f}) - Dificuldade potencial para honrar obrigações de curto prazo")
    
    # Verificar rentabilidade
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    if margem_liquida < 0:
        ressalvas.append(f"Margem líquida negativa ({margem_liquida:.1f}%) - Empresa operando com prejuízo")
    elif setor == 'agricultura' and margem_liquida < 8:
        ressalvas.append(f"Margem líquida abaixo da média do agronegócio ({margem_liquida:.1f}%) - Sugere necessidade de otimização de custos")
    elif setor != 'agricultura' and margem_liquida < 2:
        ressalvas.append(f"Margem líquida baixa ({margem_liquida:.1f}%) - Baixa capacidade de geração de lucros")
    
    # Verificar ROE
    roe = indicadores['rentabilidade']['Valor (%)'].iloc[1]
    if setor == 'agricultura' and roe < 12:
        ressalvas.append(f"ROE abaixo da média do agronegócio ({roe:.1f}%) - Retorno sobre patrimônio inferior ao esperado para o setor")
    elif setor != 'agricultura' and roe < 5:
        ressalvas.append(f"ROE baixo ({roe:.1f}%) - Baixo retorno sobre o patrimônio líquido")
    
    # Verificar endividamento
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    if setor == 'agricultura' and endividamento > 50:
        ressalvas.append(f"Endividamento elevado para agronegócio ({endividamento:.1f}%) - Setor tradicionalmente opera com menor alavancagem devido aos riscos")
    elif setor != 'agricultura' and endividamento > 70:
        ressalvas.append(f"Endividamento elevado ({endividamento:.1f}%) - Alto risco financeiro")
    
    if not ressalvas:
        if setor == 'agricultura':
            ressalvas.append("Indicadores dentro dos padrões esperados para empresas do agronegócio")
        else:
            ressalvas.append("Não foram identificadas ressalvas significativas nos indicadores analisados")
    
    return ressalvas

def identificar_pontos_positivos(indicadores, setor=None):
    """
    Identifica pontos fortes nos indicadores
    """
    pontos_positivos = []
    
    # Verificar liquidez
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    if setor == 'agricultura' and liquidez_corrente >= 1.6:
        pontos_positivos.append(f"Excelente liquidez para agronegócio ({liquidez_corrente:.2f}) - Boa capacidade para enfrentar sazonalidade")
    elif setor != 'agricultura' and liquidez_corrente >= 1.5:
        pontos_positivos.append(f"Excelente liquidez corrente ({liquidez_corrente:.2f}) - Boa capacidade de pagamento")
    
    # Verificar rentabilidade
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    if setor == 'agricultura' and margem_liquida >= 12:
        pontos_positivos.append(f"Excelente margem líquida para agronegócio ({margem_liquida:.1f}%) - Superior à média do setor")
    elif setor != 'agricultura' and margem_liquida >= 10:
        pontos_positivos.append(f"Excelente margem líquida ({margem_liquida:.1f}%) - Boa eficiência operacional")
    
    # Verificar ROE
    roe = indicadores['rentabilidade']['Valor (%)'].iloc[1]
    if setor == 'agricultura' and roe >= 18:
        pontos_positivos.append(f"Excelente ROE para agronegócio ({roe:.1f}%) - Retorno superior à média do setor agrícola")
    elif setor != 'agricultura' and roe >= 15:
        pontos_positivos.append(f"Excelente ROE ({roe:.1f}%) - Alto retorno para os acionistas")
    
    # Verificar endividamento
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    if setor == 'agricultura' and endividamento <= 35:
        pontos_positivos.append(f"Endividamento conservador para agronegócio ({endividamento:.1f}%) - Estrutura financeira sólida para o setor")
    elif setor != 'agricultura' and endividamento <= 30:
        pontos_positivos.append(f"Baixo endividamento ({endividamento:.1f}%) - Baixo risco financeiro")
    
    if not pontos_positivos:
        if setor == 'agricultura':
            pontos_positivos.append("Indicadores alinhados com as características do agronegócio")
        else:
            pontos_positivos.append("Indicadores dentro dos padrões de mercado")
    
    return pontos_positivos

def classificar_situacao_geral(indicadores):
    """
    Classifica a situação geral da empresa
    """
    pontuacao = 0
    
    # Pontuação por liquidez
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    if liquidez_corrente >= 1.5:
        pontuacao += 3
    elif liquidez_corrente >= 1.0:
        pontuacao += 2
    elif liquidez_corrente >= 0.5:
        pontuacao += 1
    
    # Pontuação por rentabilidade
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    if margem_liquida >= 10:
        pontuacao += 3
    elif margem_liquida >= 5:
        pontuacao += 2
    elif margem_liquida >= 0:
        pontuacao += 1
    
    # Pontuação por endividamento (inverso)
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    if endividamento <= 30:
        pontuacao += 3
    elif endividamento <= 50:
        pontuacao += 2
    elif endividamento <= 70:
        pontuacao += 1
    
    # Classificação final
    if pontuacao >= 7:
        return "SAUDÁVEL"
    elif pontuacao >= 4:
        return "MODERADA"
    else:
        return "ATENÇÃO"

def exportar_parecer_pdf(parecer_info, empresa, periodo, analista):
    """
    Exporta o parecer em formato PDF (função placeholder)
    """
    # Implementar exportação PDF usando reportlab ou similar
    pass

def exportar_parecer_word(parecer_info, empresa, periodo, analista):
    """
    Exporta o parecer em formato Word (função placeholder)
    """
    # Implementar exportação Word usando python-docx
    return "Funcionalidade em desenvolvimento"

def gerar_parecer_liquidez(liquidez_corrente, liquidez_seca, liquidez_imediata):
    """
    Gera parecer técnico detalhado sobre indicadores de liquidez
    """
    parecer = f"""LIQUIDEZ CORRENTE ({liquidez_corrente:.2f})

{interpretar_liquidez_corrente_detalhado(liquidez_corrente)}

O índice de {liquidez_corrente:.2f} indica que para cada R$ 1,00 de obrigação de curto prazo, a empresa dispõe de R$ {liquidez_corrente:.2f} em ativos circulantes. {avaliar_tendencia_liquidez_corrente(liquidez_corrente)}

LIQUIDEZ SECA ({liquidez_seca:.2f})

{interpretar_liquidez_seca_detalhado(liquidez_seca)}

Este indicador, ao excluir os estoques do cálculo, oferece uma visão mais conservadora da capacidade de pagamento imediato. {avaliar_qualidade_liquidez_seca(liquidez_seca)}

LIQUIDEZ IMEDIATA ({liquidez_imediata:.2f})

{interpretar_liquidez_imediata_detalhado(liquidez_imediata)}

A análise conjunta destes indicadores revela que {conclusao_analise_liquidez(liquidez_corrente, liquidez_seca, liquidez_imediata)}"""

    return parecer

def gerar_parecer_rentabilidade(margem_liquida, roe, roa):
    """
    Gera parecer técnico detalhado sobre indicadores de rentabilidade
    """
    parecer = f"""MARGEM LÍQUIDA ({margem_liquida:.1f}%)

{interpretar_margem_liquida_detalhado(margem_liquida)}

Para cada R$ 100,00 de receita líquida, a empresa gera R$ {margem_liquida:.1f} de lucro líquido. {avaliar_eficiencia_operacional(margem_liquida)}

RETURN ON EQUITY - ROE ({roe:.1f}%)

{interpretar_roe_detalhado(roe)}

O ROE de {roe:.1f}% indica que {avaliar_retorno_acionistas(roe)} {comparar_roe_mercado(roe)}

RETURN ON ASSETS - ROA ({roa:.1f}%)

{interpretar_roa_detalhado(roa)}

A análise integrada dos indicadores de rentabilidade demonstra que {conclusao_analise_rentabilidade(margem_liquida, roe, roa)}"""

    return parecer

def gerar_parecer_endividamento(endividamento, participacao_capital):
    """
    Gera parecer técnico detalhado sobre estrutura de capital
    """
    parecer = f"""ENDIVIDAMENTO TOTAL ({endividamento:.1f}%)

{interpretar_endividamento_detalhado(endividamento)}

Do total de ativos da empresa, {endividamento:.1f}% são financiados por capital de terceiros. {avaliar_risco_financeiro(endividamento)}

PARTICIPAÇÃO DO CAPITAL DE TERCEIROS ({participacao_capital:.1f}%)

{interpretar_participacao_capital_detalhado(participacao_capital)}

A estrutura de capital revela que {conclusao_analise_endividamento(endividamento, participacao_capital)} {recomendar_estrutura_capital(endividamento, participacao_capital)}"""

    return parecer

def gerar_consideracoes_finais(situacao_geral, indicadores):
    """
    Gera considerações finais baseadas na análise completa
    """
    if situacao_geral == "SAUDÁVEL":
        return """A empresa demonstra solidez financeira em todas as dimensões analisadas. Os indicadores de liquidez asseguram capacidade adequada para honrar compromissos de curto prazo, enquanto os índices de rentabilidade evidenciam eficiência na geração de valor para os acionistas. A estrutura de capital apresenta-se equilibrada, com níveis de endividamento que não comprometem a sustentabilidade do negócio.

Esta configuração financeira favorável posiciona a empresa em condições vantajosas para aproveitar oportunidades de crescimento e enfrentar eventuais adversidades de mercado."""
    
    elif situacao_geral == "MODERADA":
        return """A análise revela uma situação financeira que, embora não apresente riscos imediatos significativos, demanda atenção gerencial em determinados aspectos. Alguns indicadores situam-se em patamares que, conquanto aceitáveis, oferecem margem para melhorias.

Recomenda-se monitoramento contínuo dos indicadores que apresentaram desempenho inferior às referências setoriais, com implementação de ações corretivas pontuais para otimização da performance financeira."""
    
    else:
        return """Os indicadores analisados sinalizam a necessidade de intervenção imediata da administração. Alguns parâmetros encontram-se em níveis que podem comprometer a continuidade operacional da empresa se não forem adequadamente endereçados.

É imperativo que sejam implementadas medidas urgentes de reestruturação financeira, incluindo revisão da política de capital de giro, otimização da estrutura de custos e eventual renegociação de passivos, visando restabelecer o equilíbrio econômico-financeiro."""

def gerar_recomendacoes_estrategicas(situacao_geral, indicadores):
    """
    Gera recomendações estratégicas baseadas na análise
    """
    recomendacoes = """RECOMENDAÇÕES ESTRATÉGICAS:

"""
    
    liquidez_corrente = indicadores['liquidez']['Valor'].iloc[0]
    margem_liquida = indicadores['rentabilidade']['Valor (%)'].iloc[0]
    roe = indicadores['rentabilidade']['Valor (%)'].iloc[1]
    endividamento = indicadores['alavancagem']['Valor (%)'].iloc[0]
    
    if liquidez_corrente < 1.0:
        recomendacoes += "• LIQUIDEZ: Implementar política rigorosa de gestão de capital de giro, priorizando aceleração do ciclo de recebimentos e otimização dos níveis de estoque.\n\n"
    elif liquidez_corrente > 2.0:
        recomendacoes += "• LIQUIDEZ: Avaliar oportunidades de investimento dos recursos ociosos para maximização da rentabilidade do capital circulante.\n\n"
    
    if margem_liquida < 5:
        recomendacoes += "• RENTABILIDADE: Revisar estrutura de custos e despesas operacionais, buscando ganhos de eficiência e otimização de processos.\n\n"
    
    if roe < 10:
        recomendacoes += "• RETORNO AOS ACIONISTAS: Desenvolver estratégias para melhoria do ROE através de otimização operacional ou revisão da estrutura de capital.\n\n"
    
    if endividamento > 60:
        recomendacoes += "• ESTRUTURA DE CAPITAL: Considerar captação de recursos próprios ou amortização de dívidas para redução do risco financeiro.\n\n"
    
    recomendacoes += "• MONITORAMENTO: Estabelecer sistema de acompanhamento mensal dos indicadores-chave para detecção precoce de desvios.\n\n"
    recomendacoes += "• BENCHMARKING: Realizar análise comparativa com empresas do mesmo setor para identificação de oportunidades de melhoria."
    
    return recomendacoes

# Funções auxiliares para interpretação detalhada

def interpretar_liquidez_corrente_detalhado(valor):
    if valor >= 2.0:
        return "EXCELENTE: A empresa apresenta folga financeira substancial para honrar suas obrigações de curto prazo. Este nível pode indicar recursos ociosos que poderiam ser melhor aplicados em oportunidades de investimento."
    elif valor >= 1.5:
        return "MUITO BOM: Situação financeira sólida com margem de segurança adequada para eventuais contingências. A empresa demonstra boa gestão de capital de giro."
    elif valor >= 1.0:
        return "ADEQUADO: A empresa possui capacidade de pagamento suficiente, embora com margem de segurança limitada. Recomenda-se monitoramento contínuo."
    elif valor >= 0.8:
        return "ATENÇÃO: Situação que requer acompanhamento rigoroso. A empresa pode enfrentar dificuldades para honrar compromissos de curto prazo em cenários adversos."
    else:
        return "CRÍTICO: A empresa apresenta sérias dificuldades de liquidez. Ações imediatas são necessárias para evitar problemas de solvência."

def interpretar_liquidez_seca_detalhado(valor):
    if valor >= 1.0:
        return "EXCELENTE: Mesmo excluindo os estoques, a empresa mantém capacidade robusta de pagamento imediato, demonstrando qualidade superior dos ativos circulantes."
    elif valor >= 0.8:
        return "BOM: Capacidade satisfatória de honrar obrigações sem depender da conversão de estoques em dinheiro."
    elif valor >= 0.6:
        return "ADEQUADO: Situação aceitável, embora com dependência moderada da realização dos estoques para cumprimento das obrigações."
    else:
        return "ATENÇÃO: Alta dependência dos estoques para manutenção da liquidez, indicando necessidade de otimização da gestão de ativos circulantes."

def interpretar_liquidez_imediata_detalhado(valor):
    if valor >= 0.5:
        return "EXCELENTE: A empresa mantém disponibilidades elevadas, assegurando capacidade imediata de pagamento sem necessidade de conversão de outros ativos."
    elif valor >= 0.2:
        return "BOM: Nível adequado de recursos imediatamente disponíveis para fazer frente às obrigações urgentes."
    elif valor >= 0.1:
        return "ADEQUADO: Disponibilidades suficientes para operações correntes, embora limitadas para contingências."
    else:
        return "BAIXO: Recursos imediatamente disponíveis insuficientes, indicando dependência da conversão de outros ativos circulantes."

def interpretar_margem_liquida_detalhado(valor):
    if valor >= 20:
        return "EXCEPCIONAL: Margem líquida extraordinária, indicando altíssima eficiência operacional e excelente posicionamento competitivo no mercado."
    elif valor >= 15:
        return "EXCELENTE: Performance superior demonstrando excelente controle de custos e eficiência na geração de resultados."
    elif valor >= 10:
        return "MUITO BOM: Margem líquida robusta, evidenciando boa gestão operacional e capacidade competitiva sólida."
    elif valor >= 5:
        return "BOM: Margem satisfatória, embora com oportunidades de melhoria através de otimização operacional."
    elif valor >= 0:
        return "ATENÇÃO: Margem líquida baixa indica necessidade de revisão da estrutura de custos e estratégia de precificação."
    else:
        return "CRÍTICO: Empresa operando com prejuízo, situação insustentável que demanda reestruturação imediata."

def interpretar_roe_detalhado(valor):
    if valor >= 20:
        return "EXCEPCIONAL: Retorno extraordinário aos acionistas, superando significativamente as expectativas do mercado."
    elif valor >= 15:
        return "EXCELENTE: ROE superior demonstrando excelente capacidade de geração de valor para os proprietários."
    elif valor >= 12:
        return "MUITO BOM: Retorno satisfatório que supera a média do mercado."
    elif valor >= 8:
        return "BOM: Retorno adequado aos acionistas, embora com potencial de melhoria."
    elif valor >= 0:
        return "BAIXO: Retorno insuficiente aos acionistas, sinalizando necessidade de melhorias na eficiência operacional."
    else:
        return "CRÍTICO: Destruição de valor aos acionistas, situação que demanda intervenção urgente."

def interpretar_roa_detalhado(valor):
    if valor >= 15:
        return "EXCEPCIONAL: Eficiência extraordinária na utilização dos ativos para geração de lucros."
    elif valor >= 10:
        return "EXCELENTE: Muito boa capacidade de geração de resultados a partir dos ativos disponíveis."
    elif valor >= 5:
        return "BOM: Utilização adequada dos ativos, embora com oportunidades de otimização."
    elif valor >= 2:
        return "ADEQUADO: Eficiência moderada na gestão de ativos."
    elif valor >= 0:
        return "BAIXO: Baixa produtividade dos ativos na geração de resultados."
    else:
        return "CRÍTICO: Ativos gerando prejuízos, indicando sérias deficiências operacionais."

def interpretar_endividamento_detalhado(valor):
    if valor <= 20:
        return "EXCELENTE: Baixíssimo nível de endividamento proporciona grande flexibilidade financeira e mínimo risco de solvência."
    elif valor <= 40:
        return "BOM: Nível prudente de endividamento que permite alavancagem sem comprometer a segurança financeira."
    elif valor <= 60:
        return "MODERADO: Endividamento em patamar controlável, embora requeira monitoramento da capacidade de pagamento."
    elif valor <= 80:
        return "ELEVADO: Alto grau de alavancagem que pode limitar a flexibilidade financeira e aumentar o risco."
    else:
        return "CRÍTICO: Endividamento excessivo que compromete a estabilidade financeira e requer reestruturação urgente."

def interpretar_participacao_capital_detalhado(valor):
    if valor <= 30:
        return "CONSERVADORA: Estrutura de capital predominantemente baseada em recursos próprios, oferecendo máxima segurança financeira."
    elif valor <= 70:
        return "EQUILIBRADA: Composição adequada entre capital próprio e de terceiros, otimizando o custo de capital."
    elif valor <= 150:
        return "ALAVANCADA: Significativa participação de capital de terceiros requer gestão cuidadosa do risco financeiro."
    else:
        return "ALTAMENTE ALAVANCADA: Estrutura de capital com predominância excessiva de recursos de terceiros, elevando substancialmente o risco."

# Funções de avaliação adicional

def avaliar_tendencia_liquidez_corrente(valor):
    if valor >= 1.5:
        return "Esta posição confere à empresa significativa margem de segurança para navegação em cenários econômicos adversos."
    elif valor >= 1.0:
        return "Embora adequado, este nível oferece margem de segurança limitada em situações de estresse financeiro."
    else:
        return "Este patamar indica vulnerabilidade da empresa a choques de liquidez e variações no ciclo operacional."

def avaliar_qualidade_liquidez_seca(valor):
    if valor >= 0.8:
        return "A qualidade dos ativos circulantes é elevada, com baixa dependência de realização de estoques."
    else:
        return "A empresa apresenta dependência significativa dos estoques para manutenção da liquidez."

def avaliar_eficiencia_operacional(valor):
    if valor >= 10:
        return "Este patamar reflete excelente eficiência operacional e sólido posicionamento competitivo."
    elif valor >= 5:
        return "Indica gestão operacional competente, embora com oportunidades de otimização."
    else:
        return "Sinaliza necessidade de revisão da estratégia operacional e estrutura de custos."

def avaliar_retorno_acionistas(valor):
    if valor >= 15:
        return "os acionistas obtêm retorno excepcional sobre seu investimento"
    elif valor >= 10:
        return "o retorno aos acionistas situa-se em patamar satisfatório"
    else:
        return "o retorno aos acionistas encontra-se abaixo das expectativas de mercado"

def comparar_roe_mercado(valor):
    if valor >= 15:
        return "superando significativamente os benchmarks setoriais."
    elif valor >= 10:
        return "mantendo-se alinhado com as melhores práticas do setor."
    else:
        return "situando-se abaixo da média setorial."

def avaliar_risco_financeiro(valor):
    if valor <= 40:
        return "Este nível representa baixo risco financeiro e elevada flexibilidade para captações futuras."
    elif valor <= 60:
        return "Configura risco moderado que requer monitoramento da capacidade de geração de caixa."
    else:
        return "Representa alto risco financeiro que pode limitar o acesso a financiamentos e comprometer a solvência."

def conclusao_analise_liquidez(corrente, seca, imediata):
    if corrente >= 1.5 and seca >= 0.8:
        return "a empresa possui excelente capacidade de pagamento em todas as dimensões temporais analisadas."
    elif corrente >= 1.0 and seca >= 0.6:
        return "a empresa mantém capacidade adequada de honrar seus compromissos de curto prazo."
    else:
        return "a empresa enfrenta restrições de liquidez que merecem atenção prioritária da administração."

def conclusao_analise_rentabilidade(margem, roe, roa):
    if margem >= 10 and roe >= 15:
        return "excelente performance na geração de valor, com eficiência operacional superior e retorno excepcional aos acionistas."
    elif margem >= 5 and roe >= 10:
        return "performance satisfatória na criação de valor, com oportunidades de otimização identificadas."
    else:
        return "performance aquém do potencial, demandando revisão estratégica para melhoria dos resultados."

def conclusao_analise_endividamento(endividamento, participacao):
    if endividamento <= 40:
        return "uma estrutura de capital conservadora que oferece elevada flexibilidade financeira."
    elif endividamento <= 60:
        return "um perfil de endividamento equilibrado que requer gestão prudente dos recursos."
    else:
        return "um grau elevado de alavancagem que demanda atenção especial na gestão do risco financeiro."

def recomendar_estrutura_capital(endividamento, participacao):
    if endividamento > 70:
        return "Recomenda-se avaliação de alternativas para redução do endividamento através de capitalização ou amortização de dívidas."
    elif endividamento < 30:
        return "A empresa possui capacidade para alavancagem adicional caso identifique oportunidades de investimento atrativas."
    else:
        return "A atual estrutura encontra-se em patamar adequado, devendo ser mantida com acompanhamento contínuo."
