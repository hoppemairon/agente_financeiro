"""
Módulo para análise completa da Demonstração do Resultado do Exercício (DRE)
Desenvolvido para análise financeira corporativa avançada
"""
import pandas as pd
import numpy as np

class AnalisadorDRE:
    """Classe para análise completa da DRE"""
    
    def __init__(self):
        self.estrutura_dre = {
            'receita_bruta': 0,
            'deducoes_vendas': 0,
            'receita_liquida': 0,
            'custo_produtos_vendidos': 0,
            'lucro_bruto': 0,
            'despesas_vendas': 0,
            'despesas_administrativas': 0,
            'despesas_gerais': 0,
            'despesas_operacionais_totais': 0,
            'lucro_operacional': 0,
            'receitas_financeiras': 0,
            'despesas_financeiras': 0,
            'resultado_financeiro': 0,
            'ebitda': 0,
            'depreciacao_amortizacao': 0,
            'ebit': 0,
            'resultado_antes_ir': 0,
            'imposto_renda': 0,
            'lucro_liquido': 0
        }
        
        # Mapeamento de contas comuns para padronização
        self.mapeamento_contas = {
            'receita bruta': 'receita_bruta',
            'receita de vendas': 'receita_bruta',
            'faturamento bruto': 'receita_bruta',
            'vendas brutas': 'receita_bruta',
            
            'deduções': 'deducoes_vendas',
            'deduções de vendas': 'deducoes_vendas',
            'impostos sobre vendas': 'deducoes_vendas',
            'devoluções': 'deducoes_vendas',
            
            'receita líquida': 'receita_liquida',
            'receita de vendas líquida': 'receita_liquida',
            'vendas líquidas': 'receita_liquida',
            
            'cpv': 'custo_produtos_vendidos',
            'custo dos produtos vendidos': 'custo_produtos_vendidos',
            'custo das mercadorias vendidas': 'custo_produtos_vendidos',
            'custo direto': 'custo_produtos_vendidos',
            
            'lucro bruto': 'lucro_bruto',
            'resultado bruto': 'lucro_bruto',
            
            'despesas de vendas': 'despesas_vendas',
            'despesas comerciais': 'despesas_vendas',
            'despesas com vendas': 'despesas_vendas',
            
            'despesas administrativas': 'despesas_administrativas',
            'despesas gerais e administrativas': 'despesas_administrativas',
            
            'ebitda': 'ebitda',
            'lajida': 'ebitda',
            
            'depreciação': 'depreciacao_amortizacao',
            'amortização': 'depreciacao_amortizacao',
            'depreciação e amortização': 'depreciacao_amortizacao',
            
            'ebit': 'ebit',
            'lajir': 'ebit',
            'lucro operacional': 'ebit',
            
            'receitas financeiras': 'receitas_financeiras',
            'receitas não operacionais': 'receitas_financeiras',
            
            'despesas financeiras': 'despesas_financeiras',
            'despesas não operacionais': 'despesas_financeiras',
            
            'lucro líquido': 'lucro_liquido',
            'resultado líquido': 'lucro_liquido',
            'lucro do período': 'lucro_liquido',
            
            'imposto de renda': 'imposto_renda',
            'ir e csll': 'imposto_renda',
            'tributos sobre o lucro': 'imposto_renda'
        }
    
    def processar_dados_dre(self, dados_df):
        """Processa DataFrame da DRE e estrutura os dados"""
        dre_processada = self.estrutura_dre.copy()
        
        for _, row in dados_df.iterrows():
            conta = str(row.get('Conta', '')).lower().strip()
            valor_atual = float(row.get('Valor_Atual', 0))
            
            # Mapear conta para estrutura padronizada
            if conta in self.mapeamento_contas:
                campo = self.mapeamento_contas[conta]
                dre_processada[campo] = valor_atual
        
        # Calcular campos derivados
        dre_processada = self._calcular_campos_derivados(dre_processada)
        
        return dre_processada
    
    def _calcular_campos_derivados(self, dre):
        """Calcula campos que podem ser derivados de outros"""
        # Receita Líquida
        if dre['receita_liquida'] == 0 and dre['receita_bruta'] > 0:
            dre['receita_liquida'] = dre['receita_bruta'] - dre['deducoes_vendas']
        
        # Lucro Bruto
        if dre['lucro_bruto'] == 0 and dre['receita_liquida'] > 0:
            dre['lucro_bruto'] = dre['receita_liquida'] - dre['custo_produtos_vendidos']
        
        # Despesas Operacionais Totais
        if dre['despesas_operacionais_totais'] == 0:
            dre['despesas_operacionais_totais'] = (
                dre['despesas_vendas'] + 
                dre['despesas_administrativas'] + 
                dre['despesas_gerais']
            )
        
        # Lucro Operacional
        if dre['lucro_operacional'] == 0:
            dre['lucro_operacional'] = dre['lucro_bruto'] - dre['despesas_operacionais_totais']
        
        # Resultado Financeiro
        if dre['resultado_financeiro'] == 0:
            dre['resultado_financeiro'] = dre['receitas_financeiras'] - dre['despesas_financeiras']
        
        # EBITDA (se não informado, calcular aproximação)
        if dre['ebitda'] == 0:
            dre['ebitda'] = dre['lucro_operacional'] + dre['depreciacao_amortizacao']
        
        # EBIT
        if dre['ebit'] == 0:
            dre['ebit'] = dre['ebitda'] - dre['depreciacao_amortizacao']
        
        # Resultado antes IR
        if dre['resultado_antes_ir'] == 0:
            dre['resultado_antes_ir'] = dre['ebit'] + dre['resultado_financeiro']
        
        return dre
    
    def calcular_indicadores_dre(self, dre_atual, dre_anterior=None):
        """Calcula indicadores específicos da DRE"""
        indicadores = {}
        
        receita_liquida = dre_atual['receita_liquida']
        
        if receita_liquida > 0:
            # Margens de Rentabilidade
            indicadores['margem_bruta'] = (dre_atual['lucro_bruto'] / receita_liquida) * 100
            indicadores['margem_ebitda'] = (dre_atual['ebitda'] / receita_liquida) * 100
            indicadores['margem_ebit'] = (dre_atual['ebit'] / receita_liquida) * 100
            indicadores['margem_liquida'] = (dre_atual['lucro_liquido'] / receita_liquida) * 100
            
            # Participação de Custos e Despesas
            indicadores['participacao_cpv'] = (dre_atual['custo_produtos_vendidos'] / receita_liquida) * 100
            indicadores['participacao_desp_vendas'] = (dre_atual['despesas_vendas'] / receita_liquida) * 100
            indicadores['participacao_desp_admin'] = (dre_atual['despesas_administrativas'] / receita_liquida) * 100
            indicadores['participacao_desp_operacionais'] = (dre_atual['despesas_operacionais_totais'] / receita_liquida) * 100
            
            # Eficiência Financeira
            if dre_atual['despesas_financeiras'] > 0:
                indicadores['cobertura_juros'] = dre_atual['ebit'] / dre_atual['despesas_financeiras']
            else:
                indicadores['cobertura_juros'] = float('inf')
        else:
            # Valores zerados se não houver receita
            for key in ['margem_bruta', 'margem_ebitda', 'margem_ebit', 'margem_liquida',
                       'participacao_cpv', 'participacao_desp_vendas', 'participacao_desp_admin',
                       'participacao_desp_operacionais']:
                indicadores[key] = 0
            indicadores['cobertura_juros'] = 0
        
        # Indicadores de Crescimento (se período anterior disponível)
        if dre_anterior:
            receita_ant = dre_anterior['receita_liquida']
            lucro_ant = dre_anterior['lucro_liquido']
            ebitda_ant = dre_anterior['ebitda']
            
            if receita_ant > 0:
                indicadores['crescimento_receita'] = ((receita_liquida - receita_ant) / receita_ant) * 100
            else:
                indicadores['crescimento_receita'] = 0
                
            if lucro_ant != 0:
                indicadores['crescimento_lucro'] = ((dre_atual['lucro_liquido'] - lucro_ant) / abs(lucro_ant)) * 100
            else:
                indicadores['crescimento_lucro'] = 0
                
            if ebitda_ant > 0:
                indicadores['crescimento_ebitda'] = ((dre_atual['ebitda'] - ebitda_ant) / ebitda_ant) * 100
            else:
                indicadores['crescimento_ebitda'] = 0
        
        return indicadores
    
    def analise_vertical_dre(self, dre_dados):
        """Análise vertical da DRE - participação de cada item na receita líquida"""
        receita_liquida = dre_dados['receita_liquida']
        
        if receita_liquida <= 0:
            return pd.DataFrame()
        
        itens_analise = [
            ('Receita Bruta', dre_dados['receita_bruta']),
            ('(-) Deduções de Vendas', -dre_dados['deducoes_vendas']),
            ('= Receita Líquida', dre_dados['receita_liquida']),
            ('(-) CPV', -dre_dados['custo_produtos_vendidos']),
            ('= Lucro Bruto', dre_dados['lucro_bruto']),
            ('(-) Despesas de Vendas', -dre_dados['despesas_vendas']),
            ('(-) Despesas Administrativas', -dre_dados['despesas_administrativas']),
            ('(-) Outras Despesas Operacionais', -dre_dados['despesas_gerais']),
            ('= Lucro Operacional', dre_dados['lucro_operacional']),
            ('(+/-) Resultado Financeiro', dre_dados['resultado_financeiro']),
            ('= EBITDA', dre_dados['ebitda']),
            ('(-) Depreciação e Amortização', -dre_dados['depreciacao_amortizacao']),
            ('= EBIT (LAJIR)', dre_dados['ebit']),
            ('= Resultado antes do IR', dre_dados['resultado_antes_ir']),
            ('(-) Imposto de Renda', -dre_dados['imposto_renda']),
            ('= LUCRO LÍQUIDO', dre_dados['lucro_liquido'])
        ]
        
        df_analise = []
        for item, valor in itens_analise:
            participacao = (valor / receita_liquida) * 100 if receita_liquida > 0 else 0
            df_analise.append({
                'Item_DRE': item,
                'Valor': valor,
                'Participacao_Percentual': participacao
            })
        
        return pd.DataFrame(df_analise)
    
    def gerar_analise_horizontal_dre(self, dre_atual, dre_anterior):
        """Análise horizontal da DRE - comparação entre períodos"""
        if not dre_anterior:
            return pd.DataFrame()
        
        itens_comparacao = [
            ('Receita Líquida', dre_atual['receita_liquida'], dre_anterior['receita_liquida']),
            ('CPV', dre_atual['custo_produtos_vendidos'], dre_anterior['custo_produtos_vendidos']),
            ('Lucro Bruto', dre_atual['lucro_bruto'], dre_anterior['lucro_bruto']),
            ('Despesas Operacionais', dre_atual['despesas_operacionais_totais'], dre_anterior['despesas_operacionais_totais']),
            ('EBITDA', dre_atual['ebitda'], dre_anterior['ebitda']),
            ('EBIT', dre_atual['ebit'], dre_anterior['ebit']),
            ('Resultado Financeiro', dre_atual['resultado_financeiro'], dre_anterior['resultado_financeiro']),
            ('Lucro Líquido', dre_atual['lucro_liquido'], dre_anterior['lucro_liquido'])
        ]
        
        df_horizontal = []
        for item, atual, anterior in itens_comparacao:
            variacao_absoluta = atual - anterior
            variacao_percentual = ((atual - anterior) / abs(anterior) * 100) if anterior != 0 else 0
            
            df_horizontal.append({
                'Item_DRE': item,
                'Periodo_Anterior': anterior,
                'Periodo_Atual': atual,
                'Variacao_Absoluta': variacao_absoluta,
                'Variacao_Percentual': variacao_percentual
            })
        
        return pd.DataFrame(df_horizontal)

def formatar_dre_para_exibicao(dre_dados):
    """Formata dados da DRE para exibição profissional"""
    formatado = {}
    
    for chave, valor in dre_dados.items():
        if valor >= 1000000:
            formatado[chave] = f"R$ {valor/1000000:,.2f} M".replace(',', 'X').replace('.', ',').replace('X', '.')
        elif valor >= 1000:
            formatado[chave] = f"R$ {valor/1000:,.2f} K".replace(',', 'X').replace('.', ',').replace('X', '.')
        else:
            formatado[chave] = f"R$ {valor:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    
    return formatado
