"""
Módulo de Indicadores Financeiros Avançados
Sistema completo de análise financeira corporativa
"""
import pandas as pd
import numpy as np

class IndicadoresAvancados:
    """Classe para cálculo de indicadores financeiros avançados"""
    
    def __init__(self):
        # Benchmarks setoriais para comparação
        self.benchmarks = {
            'varejo': {
                'margem_bruta': {'excelente': 35, 'bom': 25, 'adequado': 20, 'atencao': 15},
                'margem_liquida': {'excelente': 8, 'bom': 5, 'adequado': 3, 'atencao': 1},
                'roe': {'excelente': 18, 'bom': 12, 'adequado': 8, 'atencao': 5},
                'liquidez_corrente': {'excelente': 1.8, 'bom': 1.3, 'adequado': 1.0, 'atencao': 0.8},
                'giro_estoque': {'excelente': 12, 'bom': 8, 'adequado': 6, 'atencao': 4}
            },
            'industrial': {
                'margem_bruta': {'excelente': 40, 'bom': 30, 'adequado': 25, 'atencao': 20},
                'margem_liquida': {'excelente': 12, 'bom': 8, 'adequado': 5, 'atencao': 2},
                'roe': {'excelente': 20, 'bom': 15, 'adequado': 10, 'atencao': 6},
                'liquidez_corrente': {'excelente': 2.0, 'bom': 1.5, 'adequado': 1.2, 'atencao': 1.0},
                'giro_estoque': {'excelente': 8, 'bom': 6, 'adequado': 4, 'atencao': 3}
            },
            'servicos': {
                'margem_bruta': {'excelente': 50, 'bom': 40, 'adequado': 30, 'atencao': 25},
                'margem_liquida': {'excelente': 15, 'bom': 10, 'adequado': 6, 'atencao': 3},
                'roe': {'excelente': 25, 'bom': 18, 'adequado': 12, 'atencao': 8},
                'liquidez_corrente': {'excelente': 2.5, 'bom': 2.0, 'adequado': 1.5, 'atencao': 1.2},
                'giro_ativo': {'excelente': 2.5, 'bom': 2.0, 'adequado': 1.5, 'atencao': 1.0}
            },
            'tecnologia': {
                'margem_bruta': {'excelente': 60, 'bom': 50, 'adequado': 40, 'atencao': 30},
                'margem_liquida': {'excelente': 20, 'bom': 15, 'adequado': 10, 'atencao': 5},
                'roe': {'excelente': 30, 'bom': 25, 'adequado': 20, 'atencao': 15},
                'liquidez_corrente': {'excelente': 3.0, 'bom': 2.5, 'adequado': 2.0, 'atencao': 1.5},
                'crescimento_receita': {'excelente': 30, 'bom': 20, 'adequado': 15, 'atencao': 10}
            }
        }
    
    def calcular_liquidez_avancada(self, balanco_dados):
        """Calcula indicadores de liquidez expandidos"""
        try:
            # Extrair valores do balanço
            caixa = self._extrair_valor(balanco_dados, ['caixa', 'caixa e equivalentes', 'disponível'])
            contas_receber = self._extrair_valor(balanco_dados, ['contas a receber', 'duplicatas a receber', 'clientes'])
            estoque = self._extrair_valor(balanco_dados, ['estoque', 'estoques'])
            ativo_circulante = self._extrair_valor(balanco_dados, ['ativo circulante'])
            passivo_circulante = self._extrair_valor(balanco_dados, ['passivo circulante'])
            
            # Se ativo circulante não estiver disponível, calcular
            if ativo_circulante == 0:
                ativo_circulante = caixa + contas_receber + estoque
            
            indicadores = []
            
            # Liquidez Corrente
            liq_corrente = ativo_circulante / passivo_circulante if passivo_circulante > 0 else 0
            indicadores.append(['Liquidez Corrente', liq_corrente, self._avaliar_liquidez_corrente(liq_corrente)])
            
            # Liquidez Seca (Acid Test)
            liq_seca = (ativo_circulante - estoque) / passivo_circulante if passivo_circulante > 0 else 0
            indicadores.append(['Liquidez Seca', liq_seca, self._avaliar_liquidez_seca(liq_seca)])
            
            # Liquidez Imediata
            liq_imediata = caixa / passivo_circulante if passivo_circulante > 0 else 0
            indicadores.append(['Liquidez Imediata', liq_imediata, self._avaliar_liquidez_imediata(liq_imediata)])
            
            # Capital de Giro Líquido
            capital_giro = ativo_circulante - passivo_circulante
            indicadores.append(['Capital de Giro Líquido', capital_giro, self._avaliar_capital_giro(capital_giro)])
            
            # Necessidade de Capital de Giro
            ncg = (contas_receber + estoque) - self._extrair_valor(balanco_dados, ['fornecedores', 'contas a pagar'])
            indicadores.append(['Necessidade Capital de Giro', ncg, self._avaliar_ncg(ncg)])
            
            return pd.DataFrame(indicadores, columns=['Indicador', 'Valor', 'Classificacao'])
            
        except Exception as e:
            print(f"Erro no cálculo de liquidez: {e}")
            return pd.DataFrame()
    
    def calcular_rentabilidade_completa(self, balanco_dados, dre_dados):
        """Calcula indicadores de rentabilidade expandidos"""
        try:
            # Valores da DRE
            receita_liquida = dre_dados.get('receita_liquida', 0)
            lucro_bruto = dre_dados.get('lucro_bruto', 0)
            ebitda = dre_dados.get('ebitda', 0)
            ebit = dre_dados.get('ebit', 0)
            lucro_liquido = dre_dados.get('lucro_liquido', 0)
            
            # Valores do Balanço
            ativo_total = self._extrair_valor(balanco_dados, ['ativo total', 'ativo'])
            patrimonio_liquido = self._extrair_valor(balanco_dados, ['patrimônio líquido', 'pl'])
            ativo_operacional = ativo_total - self._extrair_valor(balanco_dados, ['caixa', 'aplicações financeiras'])
            
            indicadores = []
            
            # Margens de Rentabilidade
            if receita_liquida > 0:
                margem_bruta = (lucro_bruto / receita_liquida) * 100
                margem_ebitda = (ebitda / receita_liquida) * 100
                margem_ebit = (ebit / receita_liquida) * 100
                margem_liquida = (lucro_liquido / receita_liquida) * 100
                
                indicadores.extend([
                    ['Margem Bruta (%)', margem_bruta, self._avaliar_margem(margem_bruta, 'bruta')],
                    ['Margem EBITDA (%)', margem_ebitda, self._avaliar_margem(margem_ebitda, 'ebitda')],
                    ['Margem EBIT (%)', margem_ebit, self._avaliar_margem(margem_ebit, 'ebit')],
                    ['Margem Líquida (%)', margem_liquida, self._avaliar_margem(margem_liquida, 'liquida')]
                ])
            
            # Retornos sobre Investimento
            if ativo_total > 0:
                roa = (lucro_liquido / ativo_total) * 100
                rooa = (ebit / ativo_operacional) * 100 if ativo_operacional > 0 else 0
                indicadores.extend([
                    ['ROA - Return on Assets (%)', roa, self._avaliar_retorno(roa, 'roa')],
                    ['ROOA - Return on Operating Assets (%)', rooa, self._avaliar_retorno(rooa, 'rooa')]
                ])
            
            if patrimonio_liquido > 0:
                roe = (lucro_liquido / patrimonio_liquido) * 100
                indicadores.append(['ROE - Return on Equity (%)', roe, self._avaliar_retorno(roe, 'roe')])
            
            # Análise DuPont
            if receita_liquida > 0 and ativo_total > 0 and patrimonio_liquido > 0:
                margem_liquida_dupont = lucro_liquido / receita_liquida
                giro_ativo = receita_liquida / ativo_total
                alavancagem_financeira = ativo_total / patrimonio_liquido
                
                indicadores.extend([
                    ['Giro do Ativo', giro_ativo, self._avaliar_giro_ativo(giro_ativo)],
                    ['Alavancagem Financeira', alavancagem_financeira, self._avaliar_alavancagem_financeira(alavancagem_financeira)]
                ])
            
            return pd.DataFrame(indicadores, columns=['Indicador', 'Valor', 'Classificacao'])
            
        except Exception as e:
            print(f"Erro no cálculo de rentabilidade: {e}")
            return pd.DataFrame()
    
    def calcular_eficiencia_operacional(self, balanco_dados, dre_dados):
        """Calcula indicadores de eficiência operacional"""
        try:
            # Valores necessários
            receita_liquida = dre_dados.get('receita_liquida', 0)
            cpv = dre_dados.get('custo_produtos_vendidos', 0)
            
            estoque = self._extrair_valor(balanco_dados, ['estoque', 'estoques'])
            contas_receber = self._extrair_valor(balanco_dados, ['contas a receber', 'duplicatas a receber'])
            fornecedores = self._extrair_valor(balanco_dados, ['fornecedores', 'contas a pagar'])
            ativo_total = self._extrair_valor(balanco_dados, ['ativo total'])
            
            indicadores = []
            
            # Giros e Rotatividade
            giro_estoque = 0
            giro_receber = 0
            
            if receita_liquida > 0:
                giro_ativo_total = receita_liquida / ativo_total if ativo_total > 0 else 0
                indicadores.append(['Giro do Ativo Total', giro_ativo_total, self._avaliar_giro_ativo(giro_ativo_total)])
            
            if cpv > 0 and estoque > 0:
                giro_estoque = cpv / estoque
                indicadores.append(['Giro do Estoque (vezes/ano)', giro_estoque, self._avaliar_giro_estoque(giro_estoque)])
            
            if receita_liquida > 0 and contas_receber > 0:
                giro_receber = receita_liquida / contas_receber
                indicadores.append(['Giro Contas a Receber', giro_receber, self._avaliar_giro_receber(giro_receber)])
            
            # Prazos Médios (em dias)
            if giro_estoque > 0:
                prazo_estoque = 365 / giro_estoque
                indicadores.append(['Prazo Médio Estoque (dias)', prazo_estoque, self._avaliar_prazo_estoque(prazo_estoque)])
            
            if giro_receber > 0:
                prazo_recebimento = 365 / giro_receber
                indicadores.append(['Prazo Médio Recebimento (dias)', prazo_recebimento, self._avaliar_prazo_recebimento(prazo_recebimento)])
            
            if cpv > 0 and fornecedores > 0:
                giro_fornecedores = cpv / fornecedores
                prazo_pagamento = 365 / giro_fornecedores if giro_fornecedores > 0 else 0
                indicadores.append(['Prazo Médio Pagamento (dias)', prazo_pagamento, self._avaliar_prazo_pagamento(prazo_pagamento)])
            
            # Ciclo de Conversão de Caixa
            if len(indicadores) >= 3:
                prazo_estoque_val = next((ind[1] for ind in indicadores if 'Estoque' in ind[0]), 0)
                prazo_recebimento_val = next((ind[1] for ind in indicadores if 'Recebimento' in ind[0]), 0)
                prazo_pagamento_val = next((ind[1] for ind in indicadores if 'Pagamento' in ind[0]), 0)
                
                ciclo_caixa = prazo_estoque_val + prazo_recebimento_val - prazo_pagamento_val
                indicadores.append(['Ciclo de Conversão de Caixa (dias)', ciclo_caixa, self._avaliar_ciclo_caixa(ciclo_caixa)])
            
            return pd.DataFrame(indicadores, columns=['Indicador', 'Valor', 'Classificacao'])
            
        except Exception as e:
            print(f"Erro no cálculo de eficiência: {e}")
            return pd.DataFrame()
    
    def calcular_alavancagem_avancada(self, balanco_dados, dre_dados):
        """Calcula indicadores de alavancagem e estrutura de capital"""
        try:
            # Valores do Balanço
            ativo_total = self._extrair_valor(balanco_dados, ['ativo total'])
            passivo_total = self._extrair_valor(balanco_dados, ['passivo total', 'passivo'])
            patrimonio_liquido = self._extrair_valor(balanco_dados, ['patrimônio líquido'])
            passivo_circulante = self._extrair_valor(balanco_dados, ['passivo circulante'])
            passivo_nao_circulante = self._extrair_valor(balanco_dados, ['passivo não circulante', 'exigível longo prazo'])
            
            # Valores da DRE
            ebit = dre_dados.get('ebit', 0)
            despesas_financeiras = dre_dados.get('despesas_financeiras', 0)
            
            # Se passivo total não disponível, calcular
            if passivo_total == 0:
                passivo_total = ativo_total - patrimonio_liquido
            
            indicadores = []
            
            # Indicadores de Endividamento
            if ativo_total > 0:
                endividamento_total = (passivo_total / ativo_total) * 100
                endividamento_cp = (passivo_circulante / ativo_total) * 100
                endividamento_lp = (passivo_nao_circulante / ativo_total) * 100
                
                indicadores.extend([
                    ['Endividamento Total (%)', endividamento_total, self._avaliar_endividamento(endividamento_total)],
                    ['Endividamento Curto Prazo (%)', endividamento_cp, self._avaliar_endividamento_cp(endividamento_cp)],
                    ['Endividamento Longo Prazo (%)', endividamento_lp, self._avaliar_endividamento_lp(endividamento_lp)]
                ])
            
            # Composição do Endividamento
            if passivo_total > 0:
                composicao_cp = (passivo_circulante / passivo_total) * 100
                indicadores.append(['Composição Endividamento CP (%)', composicao_cp, self._avaliar_composicao_endividamento(composicao_cp)])
            
            # Participação Capital Terceiros
            if patrimonio_liquido > 0:
                part_capital_terceiros = (passivo_total / patrimonio_liquido) * 100
                indicadores.append(['Participação Capital Terceiros (%)', part_capital_terceiros, self._avaliar_part_capital_terceiros(part_capital_terceiros)])
            
            # Imobilização Patrimônio Líquido
            ativo_nao_circulante = self._extrair_valor(balanco_dados, ['ativo não circulante', 'realizável longo prazo', 'imobilizado'])
            if patrimonio_liquido > 0 and ativo_nao_circulante > 0:
                imobilizacao_pl = (ativo_nao_circulante / patrimonio_liquido) * 100
                indicadores.append(['Imobilização Patrimônio Líquido (%)', imobilizacao_pl, self._avaliar_imobilizacao_pl(imobilizacao_pl)])
            
            # Cobertura de Juros
            if despesas_financeiras > 0 and ebit > 0:
                cobertura_juros = ebit / despesas_financeiras
                indicadores.append(['Cobertura de Juros (vezes)', cobertura_juros, self._avaliar_cobertura_juros(cobertura_juros)])
            
            return pd.DataFrame(indicadores, columns=['Indicador', 'Valor', 'Classificacao'])
            
        except Exception as e:
            print(f"Erro no cálculo de alavancagem: {e}")
            return pd.DataFrame()
    
    def calcular_multiplos_valuation(self, balanco_dados, dre_dados, dados_mercado=None):
        """Calcula múltiplos de valuation (se dados de mercado disponíveis)"""
        try:
            indicadores = []
            
            # Valores básicos
            receita_liquida = dre_dados.get('receita_liquida', 0)
            lucro_liquido = dre_dados.get('lucro_liquido', 0)
            ebitda = dre_dados.get('ebitda', 0)
            patrimonio_liquido = self._extrair_valor(balanco_dados, ['patrimônio líquido'])
            
            # Book Value per Share (se dados disponíveis)
            if dados_mercado and 'acoes_em_circulacao' in dados_mercado:
                acoes = dados_mercado['acoes_em_circulacao']
                if acoes > 0:
                    vpa = patrimonio_liquido / acoes  # Valor Patrimonial por Ação
                    indicadores.append(['VPA - Valor Patrimonial por Ação', vpa, 'Informativo'])
                    
                    if lucro_liquido > 0:
                        lpa = lucro_liquido / acoes  # Lucro por Ação
                        indicadores.append(['LPA - Lucro por Ação', lpa, 'Informativo'])
                        
                        if 'preco_acao' in dados_mercado:
                            preco = dados_mercado['preco_acao']
                            pe_ratio = preco / lpa if lpa > 0 else 0
                            pbook = preco / vpa if vpa > 0 else 0
                            
                            indicadores.extend([
                                ['P/L - Preço/Lucro', pe_ratio, self._avaliar_pe_ratio(pe_ratio)],
                                ['P/VPA - Preço/Valor Patrimonial', pbook, self._avaliar_pbook(pbook)]
                            ])
            
            # Múltiplos básicos (independente de dados de mercado)
            if receita_liquida > 0:
                ebitda_margin = (ebitda / receita_liquida) * 100 if ebitda > 0 else 0
                indicadores.append(['Margem EBITDA (%)', ebitda_margin, self._avaliar_margem(ebitda_margin, 'ebitda')])
            
            # Asset Turnover
            ativo_total = self._extrair_valor(balanco_dados, ['ativo total'])
            if ativo_total > 0 and receita_liquida > 0:
                asset_turnover = receita_liquida / ativo_total
                indicadores.append(['Asset Turnover', asset_turnover, self._avaliar_asset_turnover(asset_turnover)])
            
            return pd.DataFrame(indicadores, columns=['Indicador', 'Valor', 'Classificacao'])
            
        except Exception as e:
            print(f"Erro no cálculo de múltiplos: {e}")
            return pd.DataFrame()
    
    # Métodos auxiliares para extração e avaliação
    def _extrair_valor(self, dados, nomes_possiveis):
        """Extrai valor do DataFrame baseado em possíveis nomes de conta"""
        if isinstance(dados, dict):
            for nome in nomes_possiveis:
                if nome in dados:
                    return float(dados[nome])
            return 0
        
        # Se for DataFrame
        for _, row in dados.iterrows():
            conta = str(row.get('Conta', '')).lower().strip()
            for nome in nomes_possiveis:
                if nome.lower() in conta:
                    return float(row.get('Valor_Atual', 0))
        return 0
    
    def _avaliar_liquidez_corrente(self, valor):
        if valor >= 2.0: return "EXCELENTE"
        elif valor >= 1.5: return "BOM"
        elif valor >= 1.0: return "ADEQUADO"
        elif valor >= 0.8: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_liquidez_seca(self, valor):
        if valor >= 1.2: return "EXCELENTE"
        elif valor >= 1.0: return "BOM"
        elif valor >= 0.8: return "ADEQUADO"
        elif valor >= 0.6: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_liquidez_imediata(self, valor):
        if valor >= 0.3: return "EXCELENTE"
        elif valor >= 0.2: return "BOM"
        elif valor >= 0.1: return "ADEQUADO"
        elif valor >= 0.05: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_capital_giro(self, valor):
        if valor > 0: return "POSITIVO"
        elif valor == 0: return "NEUTRO"
        else: return "NEGATIVO"
    
    def _avaliar_ncg(self, valor):
        if valor < 0: return "FAVORÁVEL"
        elif valor == 0: return "NEUTRO"
        else: return "DESFAVORÁVEL"
    
    def _avaliar_margem(self, valor, tipo):
        benchmarks = {
            'bruta': [30, 20, 15, 10],
            'ebitda': [20, 15, 10, 5],
            'ebit': [15, 10, 5, 2],
            'liquida': [10, 7, 4, 2]
        }
        
        benchmark = benchmarks.get(tipo, [10, 7, 4, 2])
        
        if valor >= benchmark[0]: return "EXCELENTE"
        elif valor >= benchmark[1]: return "BOM"
        elif valor >= benchmark[2]: return "ADEQUADO"
        elif valor >= benchmark[3]: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_retorno(self, valor, tipo):
        if tipo == 'roe':
            if valor >= 20: return "EXCELENTE"
            elif valor >= 15: return "BOM"
            elif valor >= 10: return "ADEQUADO"
            elif valor >= 5: return "ATENÇÃO"
            else: return "CRÍTICO"
        elif tipo == 'roa':
            if valor >= 10: return "EXCELENTE"
            elif valor >= 7: return "BOM"
            elif valor >= 4: return "ADEQUADO"
            elif valor >= 2: return "ATENÇÃO"
            else: return "CRÍTICO"
        else:
            if valor >= 15: return "EXCELENTE"
            elif valor >= 10: return "BOM"
            elif valor >= 6: return "ADEQUADO"
            elif valor >= 3: return "ATENÇÃO"
            else: return "CRÍTICO"
    
    def _avaliar_giro_ativo(self, valor):
        if valor >= 2.0: return "EXCELENTE"
        elif valor >= 1.5: return "BOM"
        elif valor >= 1.0: return "ADEQUADO"
        elif valor >= 0.5: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_giro_estoque(self, valor):
        if valor >= 12: return "EXCELENTE"
        elif valor >= 8: return "BOM"
        elif valor >= 6: return "ADEQUADO"
        elif valor >= 4: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_endividamento(self, valor):
        if valor <= 30: return "BAIXO"
        elif valor <= 50: return "MODERADO"
        elif valor <= 70: return "ALTO"
        else: return "MUITO ALTO"
    
    # Adicionar mais métodos de avaliação conforme necessário...
    def _avaliar_endividamento_cp(self, valor):
        if valor <= 15: return "BAIXO"
        elif valor <= 25: return "MODERADO"
        elif valor <= 35: return "ALTO"
        else: return "MUITO ALTO"
    
    def _avaliar_endividamento_lp(self, valor):
        if valor <= 25: return "BAIXO"
        elif valor <= 35: return "MODERADO"
        elif valor <= 50: return "ALTO"
        else: return "MUITO ALTO"
    
    def _avaliar_composicao_endividamento(self, valor):
        if valor <= 40: return "BOA"
        elif valor <= 60: return "ADEQUADA"
        elif valor <= 80: return "ATENÇÃO"
        else: return "CRÍTICA"
    
    def _avaliar_part_capital_terceiros(self, valor):
        if valor <= 50: return "BAIXA"
        elif valor <= 100: return "MODERADA"
        elif valor <= 200: return "ALTA"
        else: return "MUITO ALTA"
    
    def _avaliar_imobilizacao_pl(self, valor):
        if valor <= 70: return "ADEQUADA"
        elif valor <= 90: return "ATENÇÃO"
        else: return "EXCESSIVA"
    
    def _avaliar_cobertura_juros(self, valor):
        if valor >= 10: return "EXCELENTE"
        elif valor >= 5: return "BOM"
        elif valor >= 2.5: return "ADEQUADO"
        elif valor >= 1.5: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_giro_receber(self, valor):
        if valor >= 12: return "EXCELENTE"
        elif valor >= 8: return "BOM"
        elif valor >= 6: return "ADEQUADO"
        elif valor >= 4: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_prazo_estoque(self, valor):
        if valor <= 30: return "EXCELENTE"
        elif valor <= 45: return "BOM"
        elif valor <= 60: return "ADEQUADO"
        elif valor <= 90: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_prazo_recebimento(self, valor):
        if valor <= 30: return "EXCELENTE"
        elif valor <= 45: return "BOM"
        elif valor <= 60: return "ADEQUADO"
        elif valor <= 90: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_prazo_pagamento(self, valor):
        if valor >= 60: return "EXCELENTE"
        elif valor >= 45: return "BOM"
        elif valor >= 30: return "ADEQUADO"
        elif valor >= 15: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_ciclo_caixa(self, valor):
        if valor <= 30: return "EXCELENTE"
        elif valor <= 45: return "BOM"
        elif valor <= 60: return "ADEQUADO"
        elif valor <= 90: return "ATENÇÃO"
        else: return "CRÍTICO"
    
    def _avaliar_alavancagem_financeira(self, valor):
        if valor <= 2.0: return "CONSERVADORA"
        elif valor <= 3.0: return "MODERADA"
        elif valor <= 4.0: return "AGRESSIVA"
        else: return "MUITO AGRESSIVA"
    
    def _avaliar_pe_ratio(self, valor):
        if 10 <= valor <= 20: return "ADEQUADO"
        elif 5 <= valor < 10 or 20 < valor <= 25: return "ATENÇÃO"
        else: return "EXTREMO"
    
    def _avaliar_pbook(self, valor):
        if 0.8 <= valor <= 2.0: return "ADEQUADO"
        elif valor < 0.8: return "SUBAVALIADO"
        else: return "SOBREVALORIZADO"
    
    def _avaliar_asset_turnover(self, valor):
        if valor >= 1.5: return "EXCELENTE"
        elif valor >= 1.0: return "BOM"
        elif valor >= 0.7: return "ADEQUADO"
        elif valor >= 0.5: return "ATENÇÃO"
        else: return "CRÍTICO"
