import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

def calcular_indicadores(dados):
    """
    Calcula os principais indicadores financeiros
    """
    try:
        # Validar se os dados estão vazios
        if dados.empty:
            raise Exception("Dados estão vazios")
        
        # Validar se as colunas necessárias existem
        colunas_necessarias = ['Conta', 'Valor_Atual']
        for coluna in colunas_necessarias:
            if coluna not in dados.columns:
                raise Exception(f"Coluna '{coluna}' não encontrada nos dados")
        
        # Converter dados para dicionário para facilitar acesso
        dados_dict = {}
        for _, row in dados.iterrows():
            # Garantir que o valor é numérico
            try:
                valor = float(row['Valor_Atual'])
                dados_dict[str(row['Conta']).strip()] = valor
            except (ValueError, TypeError):
                dados_dict[str(row['Conta']).strip()] = 0
        
        # Indicadores de Liquidez
        liquidez_corrente = safe_divide(
            dados_dict.get('Ativo Circulante', 0),
            dados_dict.get('Passivo Circulante', 1)
        )
        
        liquidez_seca = safe_divide(
            dados_dict.get('Ativo Circulante', 0) - dados_dict.get('Estoque', 0),
            dados_dict.get('Passivo Circulante', 1)
        )
        
        liquidez_imediata = safe_divide(
            dados_dict.get('Caixa e Equivalentes', 0),
            dados_dict.get('Passivo Circulante', 1)
        )
        
        # Indicadores de Rentabilidade
        margem_liquida = safe_divide(
            dados_dict.get('Lucro Líquido', 0),
            dados_dict.get('Receita Líquida', 1)
        ) * 100
        
        roe = safe_divide(
            dados_dict.get('Lucro Líquido', 0),
            dados_dict.get('Patrimônio Líquido', 1)
        ) * 100
        
        roa = safe_divide(
            dados_dict.get('Lucro Líquido', 0),
            dados_dict.get('Ativo Total', 1)
        ) * 100
        
        # Indicadores de Alavancagem
        endividamento_total = safe_divide(
            dados_dict.get('Passivo Circulante', 0) + dados_dict.get('Passivo Não Circulante', 0),
            dados_dict.get('Ativo Total', 1)
        ) * 100
        
        participacao_capital_terceiros = safe_divide(
            dados_dict.get('Passivo Circulante', 0) + dados_dict.get('Passivo Não Circulante', 0),
            dados_dict.get('Patrimônio Líquido', 1)
        ) * 100
        
        # Organizar em dataframes com formatação de porcentagem
        indicadores = {
            'liquidez': pd.DataFrame({
                'Indicador': ['Liquidez Corrente', 'Liquidez Seca', 'Liquidez Imediata'],
                'Valor': [liquidez_corrente, liquidez_seca, liquidez_imediata],
                'Interpretação': [
                    interpretar_liquidez_corrente(liquidez_corrente),
                    interpretar_liquidez_seca(liquidez_seca),
                    interpretar_liquidez_imediata(liquidez_imediata)
                ]
            }),
            'rentabilidade': pd.DataFrame({
                'Indicador': ['Margem Líquida', 'ROE', 'ROA'],
                'Valor (%)': [margem_liquida, roe, roa],
                'Interpretação': [
                    interpretar_margem_liquida(margem_liquida),
                    interpretar_roe(roe),
                    interpretar_roa(roa)
                ]
            }),
            'alavancagem': pd.DataFrame({
                'Indicador': ['Endividamento Total', 'Participação Capital Terceiros'],
                'Valor (%)': [endividamento_total, participacao_capital_terceiros],
                'Interpretação': [
                    interpretar_endividamento(endividamento_total),
                    interpretar_participacao_capital(participacao_capital_terceiros)
                ]
            })
        }
        
        return indicadores
        
    except Exception as e:
        raise Exception(f"Erro no cálculo de indicadores: {e}")

def analise_vertical(dados):
    """
    Realiza análise vertical dos dados
    """
    try:
        if dados.empty:
            return pd.DataFrame()
            
        # Criar cópia dos dados para não modificar o original
        dados_vertical = dados.copy()
        dados_vertical['Participacao_Percentual'] = 0.0
        
        # Para cada tipo, calcular percentual em relação ao total do grupo
        tipos = dados_vertical['Tipo'].unique()
        
        for tipo in tipos:
            mask = dados_vertical['Tipo'] == tipo
            total_tipo = dados_vertical[mask]['Valor_Atual'].sum()
            
            if total_tipo != 0:
                dados_vertical.loc[mask, 'Participacao_Percentual'] = (
                    dados_vertical.loc[mask, 'Valor_Atual'] / total_tipo * 100
                )
        
        return dados_vertical[['Conta', 'Tipo', 'Valor_Atual', 'Participacao_Percentual']].round(2)
        
    except Exception as e:
        raise Exception(f"Erro na análise vertical: {e}")

def analise_horizontal(dados):
    """
    Realiza análise horizontal comparando períodos
    """
    try:
        if dados.empty or 'Valor_Anterior' not in dados.columns:
            return pd.DataFrame()
        
        dados_horizontal = dados.copy()
        
        # Calcular variação absoluta
        dados_horizontal['Variacao_Absoluta'] = (
            dados_horizontal['Valor_Atual'] - dados_horizontal['Valor_Anterior']
        )
        
        # Calcular variação percentual de forma segura
        dados_horizontal['Variacao_Percentual'] = dados_horizontal.apply(
            lambda row: safe_divide(row['Variacao_Absoluta'], row['Valor_Anterior']) * 100,
            axis=1
        )
        
        # Interpretar variação
        dados_horizontal['Interpretacao'] = dados_horizontal['Variacao_Percentual'].apply(
            interpretar_variacao_percentual
        )
        
        return dados_horizontal[[
            'Conta', 'Valor_Anterior', 'Valor_Atual', 
            'Variacao_Absoluta', 'Variacao_Percentual', 'Interpretacao'
        ]].round(2)
        
    except Exception as e:
        raise Exception(f"Erro na análise horizontal: {e}")

def criar_graficos_indicadores(indicadores):
    """
    Cria gráficos dos indicadores
    """
    graficos = {}
    
    try:
        # Gráfico de Liquidez
        fig_liquidez = go.Figure()
        liquidez_df = indicadores['liquidez']
        
        fig_liquidez.add_trace(go.Bar(
            x=liquidez_df['Indicador'],
            y=liquidez_df['Valor'],
            name='Liquidez',
            marker_color='lightblue'
        ))
        
        fig_liquidez.update_layout(
            title='Indicadores de Liquidez',
            xaxis_title='Indicadores',
            yaxis_title='Valor',
            showlegend=False
        )
        
        # Linha de referência para liquidez corrente = 1
        fig_liquidez.add_hline(y=1, line_dash="dash", line_color="red", 
                              annotation_text="Referência = 1.0")
        
        graficos['Liquidez'] = fig_liquidez
        
        # Gráfico de Rentabilidade
        fig_rentabilidade = go.Figure()
        rentabilidade_df = indicadores['rentabilidade']
        
        fig_rentabilidade.add_trace(go.Bar(
            x=rentabilidade_df['Indicador'],
            y=rentabilidade_df['Valor (%)'],
            name='Rentabilidade',
            marker_color='lightgreen'
        ))
        
        fig_rentabilidade.update_layout(
            title='Indicadores de Rentabilidade (%)',
            xaxis_title='Indicadores',
            yaxis_title='Percentual (%)',
            showlegend=False
        )
        
        graficos['Rentabilidade'] = fig_rentabilidade
        
        # Gráfico de Alavancagem
        fig_alavancagem = go.Figure()
        alavancagem_df = indicadores['alavancagem']
        
        fig_alavancagem.add_trace(go.Bar(
            x=alavancagem_df['Indicador'],
            y=alavancagem_df['Valor (%)'],
            name='Alavancagem',
            marker_color='lightcoral'
        ))
        
        fig_alavancagem.update_layout(
            title='Indicadores de Alavancagem (%)',
            xaxis_title='Indicadores',
            yaxis_title='Percentual (%)',
            showlegend=False
        )
        
        graficos['Alavancagem'] = fig_alavancagem
        
    except Exception as e:
        print(f"Erro ao criar gráficos: {e}")
    
    return graficos

# Funções auxiliares
def safe_divide(numerator, denominator):
    """Divisão segura, evitando divisão por zero"""
    if denominator == 0:
        return 0
    return numerator / denominator

def interpretar_liquidez_corrente(valor):
    if valor >= 1.5:
        return "Excelente"
    elif valor >= 1.0:
        return "Adequado"
    elif valor >= 0.5:
        return "Atenção"
    else:
        return "Crítico"

def interpretar_liquidez_seca(valor):
    if valor >= 1.0:
        return "Excelente"
    elif valor >= 0.7:
        return "Bom"
    elif valor >= 0.5:
        return "Adequado"
    else:
        return "Atenção"

def interpretar_liquidez_imediata(valor):
    if valor >= 0.3:
        return "Excelente"
    elif valor >= 0.1:
        return "Adequado"
    else:
        return "Atenção"

def interpretar_margem_liquida(valor):
    if valor >= 10:
        return "Excelente"
    elif valor >= 5:
        return "Boa"
    elif valor >= 0:
        return "Adequada"
    else:
        return "Prejuízo"

def interpretar_roe(valor):
    if valor >= 15:
        return "Excelente"
    elif valor >= 10:
        return "Bom"
    elif valor >= 5:
        return "Adequado"
    else:
        return "Baixo"

def interpretar_roa(valor):
    if valor >= 10:
        return "Excelente"
    elif valor >= 5:
        return "Bom"
    elif valor >= 2:
        return "Adequado"
    else:
        return "Baixo"

def interpretar_endividamento(valor):
    if valor <= 30:
        return "Baixo"
    elif valor <= 50:
        return "Moderado"
    elif valor <= 70:
        return "Alto"
    else:
        return "Muito Alto"

def interpretar_participacao_capital(valor):
    if valor <= 50:
        return "Baixa"
    elif valor <= 100:
        return "Moderada"
    elif valor <= 200:
        return "Alta"
    else:
        return "Muito Alta"

def interpretar_variacao_percentual(valor):
    if valor > 20:
        return "Crescimento Forte"
    elif valor > 10:
        return "Crescimento Moderado"
    elif valor > -10:
        return "Estável"
    elif valor > -20:
        return "Declínio Moderado"
    else:
        return "Declínio Forte"
