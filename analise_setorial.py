"""
Módulo de Análise Setorial e Benchmarking
Sistema de comparação com padrões setoriais e concorrentes
"""
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

class AnaliseSetorial:
    """Classe para análise setorial e benchmarking"""
    
    def __init__(self):
        # Dados setoriais atualizados (baseados em médias do mercado brasileiro)
        self.benchmarks_setoriais = {
            'varejo_alimentar': {
                'nome': 'Varejo Alimentar',
                'margem_bruta': {'p25': 20, 'mediana': 25, 'p75': 30, 'referencia': 25},
                'margem_liquida': {'p25': 2, 'mediana': 4, 'p75': 6, 'referencia': 4},
                'roe': {'p25': 8, 'mediana': 12, 'p75': 18, 'referencia': 12},
                'roa': {'p25': 3, 'mediana': 5, 'p75': 8, 'referencia': 5},
                'liquidez_corrente': {'p25': 1.0, 'mediana': 1.3, 'p75': 1.6, 'referencia': 1.3},
                'endividamento': {'p25': 35, 'mediana': 45, 'p75': 55, 'referencia': 45},
                'giro_estoque': {'p25': 8, 'mediana': 12, 'p75': 16, 'referencia': 12}
            },
            'varejo_vestuario': {
                'nome': 'Varejo Vestuário',
                'margem_bruta': {'p25': 35, 'mediana': 45, 'p75': 55, 'referencia': 45},
                'margem_liquida': {'p25': 3, 'mediana': 6, 'p75': 10, 'referencia': 6},
                'roe': {'p25': 10, 'mediana': 15, 'p75': 22, 'referencia': 15},
                'roa': {'p25': 4, 'mediana': 7, 'p75': 12, 'referencia': 7},
                'liquidez_corrente': {'p25': 1.2, 'mediana': 1.5, 'p75': 2.0, 'referencia': 1.5},
                'endividamento': {'p25': 30, 'mediana': 40, 'p75': 50, 'referencia': 40},
                'giro_estoque': {'p25': 4, 'mediana': 6, 'p75': 8, 'referencia': 6}
            },
            'industrial_alimenticio': {
                'nome': 'Industrial Alimentício',
                'margem_bruta': {'p25': 25, 'mediana': 35, 'p75': 45, 'referencia': 35},
                'margem_liquida': {'p25': 4, 'mediana': 8, 'p75': 12, 'referencia': 8},
                'roe': {'p25': 12, 'mediana': 18, 'p75': 25, 'referencia': 18},
                'roa': {'p25': 5, 'mediana': 8, 'p75': 12, 'referencia': 8},
                'liquidez_corrente': {'p25': 1.3, 'mediana': 1.7, 'p75': 2.2, 'referencia': 1.7},
                'endividamento': {'p25': 25, 'mediana': 35, 'p75': 45, 'referencia': 35},
                'giro_estoque': {'p25': 6, 'mediana': 8, 'p75': 12, 'referencia': 8}
            },
            'industrial_siderurgia': {
                'nome': 'Siderurgia e Metalurgia',
                'margem_bruta': {'p25': 15, 'mediana': 22, 'p75': 30, 'referencia': 22},
                'margem_liquida': {'p25': 2, 'mediana': 5, 'p75': 10, 'referencia': 5},
                'roe': {'p25': 8, 'mediana': 15, 'p75': 22, 'referencia': 15},
                'roa': {'p25': 3, 'mediana': 6, 'p75': 10, 'referencia': 6},
                'liquidez_corrente': {'p25': 1.4, 'mediana': 1.8, 'p75': 2.3, 'referencia': 1.8},
                'endividamento': {'p25': 30, 'mediana': 40, 'p75': 55, 'referencia': 40},
                'giro_estoque': {'p25': 4, 'mediana': 6, 'p75': 8, 'referencia': 6}
            },
            'servicos_financeiros': {
                'nome': 'Serviços Financeiros',
                'margem_bruta': {'p25': 40, 'mediana': 55, 'p75': 70, 'referencia': 55},
                'margem_liquida': {'p25': 8, 'mediana': 15, 'p75': 25, 'referencia': 15},
                'roe': {'p25': 15, 'mediana': 22, 'p75': 30, 'referencia': 22},
                'roa': {'p25': 2, 'mediana': 4, 'p75': 7, 'referencia': 4},
                'liquidez_corrente': {'p25': 1.5, 'mediana': 2.0, 'p75': 3.0, 'referencia': 2.0},
                'endividamento': {'p25': 20, 'mediana': 30, 'p75': 40, 'referencia': 30}
            },
            'tecnologia': {
                'nome': 'Tecnologia',
                'margem_bruta': {'p25': 45, 'mediana': 60, 'p75': 75, 'referencia': 60},
                'margem_liquida': {'p25': 8, 'mediana': 15, 'p75': 25, 'referencia': 15},
                'roe': {'p25': 18, 'mediana': 25, 'p75': 35, 'referencia': 25},
                'roa': {'p25': 8, 'mediana': 12, 'p75': 18, 'referencia': 12},
                'liquidez_corrente': {'p25': 2.0, 'mediana': 3.0, 'p75': 4.5, 'referencia': 3.0},
                'endividamento': {'p25': 15, 'mediana': 25, 'p75': 35, 'referencia': 25}
            },
            'energia_eletrica': {
                'nome': 'Energia Elétrica',
                'margem_bruta': {'p25': 30, 'mediana': 40, 'p75': 50, 'referencia': 40},
                'margem_liquida': {'p25': 8, 'mediana': 12, 'p75': 18, 'referencia': 12},
                'roe': {'p25': 12, 'mediana': 16, 'p75': 22, 'referencia': 16},
                'roa': {'p25': 4, 'mediana': 6, 'p75': 9, 'referencia': 6},
                'liquidez_corrente': {'p25': 1.2, 'mediana': 1.5, 'p75': 2.0, 'referencia': 1.5},
                'endividamento': {'p25': 35, 'mediana': 45, 'p75': 60, 'referencia': 45}
            },
            'telecomunicacoes': {
                'nome': 'Telecomunicações',
                'margem_bruta': {'p25': 35, 'mediana': 45, 'p75': 55, 'referencia': 45},
                'margem_liquida': {'p25': 5, 'mediana': 10, 'p75': 15, 'referencia': 10},
                'roe': {'p25': 10, 'mediana': 15, 'p75': 20, 'referencia': 15},
                'roa': {'p25': 3, 'mediana': 5, 'p75': 8, 'referencia': 5},
                'liquidez_corrente': {'p25': 0.8, 'mediana': 1.2, 'p75': 1.6, 'referencia': 1.2},
                'endividamento': {'p25': 40, 'mediana': 55, 'p75': 70, 'referencia': 55}
            },
            'construcao_civil': {
                'nome': 'Construção Civil',
                'margem_bruta': {'p25': 18, 'mediana': 25, 'p75': 35, 'referencia': 25},
                'margem_liquida': {'p25': 3, 'mediana': 6, 'p75': 10, 'referencia': 6},
                'roe': {'p25': 8, 'mediana': 14, 'p75': 20, 'referencia': 14},
                'roa': {'p25': 3, 'mediana': 5, 'p75': 8, 'referencia': 5},
                'liquidez_corrente': {'p25': 1.1, 'mediana': 1.4, 'p75': 1.8, 'referencia': 1.4},
                'endividamento': {'p25': 40, 'mediana': 55, 'p75': 70, 'referencia': 55}
            },
            'agricultura': {
                'nome': 'Agricultura e Agronegócio',
                'margem_bruta': {'p25': 25, 'mediana': 35, 'p75': 45, 'referencia': 35},
                'margem_liquida': {'p25': 5, 'mediana': 10, 'p75': 18, 'referencia': 10},
                'roe': {'p25': 8, 'mediana': 15, 'p75': 25, 'referencia': 15},
                'roa': {'p25': 4, 'mediana': 8, 'p75': 15, 'referencia': 8},
                'liquidez_corrente': {'p25': 1.2, 'mediana': 1.6, 'p75': 2.2, 'referencia': 1.6},
                'endividamento': {'p25': 30, 'mediana': 45, 'p75': 60, 'referencia': 45},
                'giro_estoque': {'p25': 3, 'mediana': 5, 'p75': 8, 'referencia': 5}
            }
        }
    
    def comparar_com_setor(self, indicadores_empresa, setor):
        """Compara indicadores da empresa com benchmarks setoriais"""
        if setor not in self.benchmarks_setoriais:
            return None
        
        benchmark = self.benchmarks_setoriais[setor]
        comparacao = []
        
        # Mapeamento de indicadores
        mapeamento = {
            'margem_bruta': ['Margem Bruta', 'margem bruta'],
            'margem_liquida': ['Margem Líquida', 'margem liquida'],
            'roe': ['ROE', 'return on equity'],
            'roa': ['ROA', 'return on assets'],
            'liquidez_corrente': ['Liquidez Corrente', 'liquidez corrente'],
            'endividamento': ['Endividamento', 'endividamento total']
        }
        
        for indicador_benchmark, nomes_empresa in mapeamento.items():
            if indicador_benchmark in benchmark:
                # Buscar valor da empresa
                valor_empresa = None
                for _, row in indicadores_empresa.iterrows():
                    nome_indicador = str(row.get('Indicador', '')).lower()
                    for nome in nomes_empresa:
                        if nome.lower() in nome_indicador:
                            valor_empresa = float(row.get('Valor', 0))
                            if 'valor (%)' in row:
                                valor_empresa = float(row.get('Valor (%)', 0))
                            break
                    if valor_empresa is not None:
                        break
                
                if valor_empresa is not None:
                    bench_data = benchmark[indicador_benchmark]
                    posicao = self._calcular_posicao_percentil(valor_empresa, bench_data)
                    
                    comparacao.append({
                        'Indicador': indicador_benchmark.replace('_', ' ').title(),
                        'Valor_Empresa': valor_empresa,
                        'P25_Setor': bench_data['p25'],
                        'Mediana_Setor': bench_data['mediana'],
                        'P75_Setor': bench_data['p75'],
                        'Referencia_Setor': bench_data['referencia'],
                        'Posicao_Percentil': posicao,
                        'Avaliacao': self._avaliar_posicao(posicao)
                    })
        
        return pd.DataFrame(comparacao)
    
    def _calcular_posicao_percentil(self, valor_empresa, benchmark):
        """Calcula em que percentil a empresa está em relação ao setor"""
        if valor_empresa <= benchmark['p25']:
            return 25
        elif valor_empresa <= benchmark['mediana']:
            return 50
        elif valor_empresa <= benchmark['p75']:
            return 75
        else:
            return 90
    
    def _avaliar_posicao(self, percentil):
        """Avalia a posição da empresa no setor"""
        if percentil >= 75:
            return "ACIMA DO MERCADO"
        elif percentil >= 50:
            return "NA MÉDIA DO MERCADO"
        elif percentil >= 25:
            return "ABAIXO DA MÉDIA"
        else:
            return "INFERIOR AO MERCADO"
    
    def gerar_grafico_benchmark(self, comparacao_df, nome_empresa):
        """Gera gráfico comparativo com benchmarks setoriais"""
        if comparacao_df.empty:
            return None
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Margens de Rentabilidade', 'Retornos sobre Investimento', 
                          'Liquidez e Endividamento', 'Posição Percentil'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"type": "bar"}]]
        )
        
        # Gráfico 1: Margens
        margens = comparacao_df[comparacao_df['Indicador'].str.contains('Margem', case=False)]
        if not margens.empty:
            fig.add_trace(
                go.Scatter(x=margens['Indicador'], y=margens['Valor_Empresa'],
                          mode='markers+lines', name=nome_empresa, 
                          marker=dict(size=10, color='blue')),
                row=1, col=1
            )
            fig.add_trace(
                go.Scatter(x=margens['Indicador'], y=margens['Mediana_Setor'],
                          mode='markers+lines', name='Mediana Setor',
                          marker=dict(size=8, color='red')),
                row=1, col=1
            )
        
        # Gráfico 2: Retornos
        retornos = comparacao_df[comparacao_df['Indicador'].str.contains('RO', case=False)]
        if not retornos.empty:
            fig.add_trace(
                go.Scatter(x=retornos['Indicador'], y=retornos['Valor_Empresa'],
                          mode='markers+lines', name=f'{nome_empresa} (Retornos)',
                          marker=dict(size=10, color='green')),
                row=1, col=2
            )
            fig.add_trace(
                go.Scatter(x=retornos['Indicador'], y=retornos['Mediana_Setor'],
                          mode='markers+lines', name='Mediana Setor (Retornos)',
                          marker=dict(size=8, color='orange')),
                row=1, col=2
            )
        
        # Gráfico 3: Liquidez e Endividamento
        outros = comparacao_df[~comparacao_df['Indicador'].str.contains('Margem|RO', case=False)]
        if not outros.empty:
            fig.add_trace(
                go.Scatter(x=outros['Indicador'], y=outros['Valor_Empresa'],
                          mode='markers+lines', name=f'{nome_empresa} (Outros)',
                          marker=dict(size=10, color='purple')),
                row=2, col=1
            )
            fig.add_trace(
                go.Scatter(x=outros['Indicador'], y=outros['Mediana_Setor'],
                          mode='markers+lines', name='Mediana Setor (Outros)',
                          marker=dict(size=8, color='brown')),
                row=2, col=1
            )
        
        # Gráfico 4: Posição Percentil
        fig.add_trace(
            go.Bar(x=comparacao_df['Indicador'], y=comparacao_df['Posicao_Percentil'],
                   name='Posição no Setor (%)', marker_color='lightblue'),
            row=2, col=2
        )
        
        fig.update_layout(
            title=f'Análise Setorial - {nome_empresa}',
            height=800,
            showlegend=True
        )
        
        return fig
    
    def gerar_relatorio_setorial(self, comparacao_df, setor, nome_empresa):
        """Gera relatório textual da análise setorial"""
        if comparacao_df.empty:
            return "Dados insuficientes para análise setorial."
        
        setor_info = self.benchmarks_setoriais.get(setor, {})
        nome_setor = setor_info.get('nome', setor)
        
        relatorio = f"""
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                           ANÁLISE SETORIAL COMPARATIVA                                      ║
║                                                 {nome_setor}                                                ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════╝

EMPRESA ANALISADA: {nome_empresa}
SETOR DE REFERÊNCIA: {nome_setor}
DATA DA ANÁLISE: {pd.Timestamp.now().strftime('%d/%m/%Y')}

═══════════════════════════════════════════════════════════════════════════════════════════════════════════════

RESUMO EXECUTIVO DA POSIÇÃO SETORIAL:

"""
        
        # Análise por categoria
        acima_mercado = len(comparacao_df[comparacao_df['Avaliacao'] == 'ACIMA DO MERCADO'])
        na_media = len(comparacao_df[comparacao_df['Avaliacao'] == 'NA MÉDIA DO MERCADO'])
        abaixo_media = len(comparacao_df[comparacao_df['Avaliacao'] == 'ABAIXO DA MÉDIA'])
        inferior = len(comparacao_df[comparacao_df['Avaliacao'] == 'INFERIOR AO MERCADO'])
        
        total_indicadores = len(comparacao_df)
        
        relatorio += f"""
PERFORMANCE GERAL NO SETOR:
• Indicadores ACIMA DO MERCADO: {acima_mercado}/{total_indicadores} ({acima_mercado/total_indicadores*100:.1f}%)
• Indicadores NA MÉDIA: {na_media}/{total_indicadores} ({na_media/total_indicadores*100:.1f}%)
• Indicadores ABAIXO DA MÉDIA: {abaixo_media}/{total_indicadores} ({abaixo_media/total_indicadores*100:.1f}%)
• Indicadores INFERIORES: {inferior}/{total_indicadores} ({inferior/total_indicadores*100:.1f}%)

"""
        
        # Análise detalhada por indicador
        relatorio += "ANÁLISE DETALHADA POR INDICADOR:\n\n"
        
        for _, row in comparacao_df.iterrows():
            indicador = row['Indicador']
            valor_empresa = row['Valor_Empresa']
            mediana_setor = row['Mediana_Setor']
            avaliacao = row['Avaliacao']
            posicao = row['Posicao_Percentil']
            
            diferenca = valor_empresa - mediana_setor
            diferenca_perc = (diferenca / mediana_setor * 100) if mediana_setor != 0 else 0
            
            relatorio += f"""
{indicador.upper()}:
• Valor da Empresa: {valor_empresa:.2f}%
• Mediana do Setor: {mediana_setor:.2f}%
• Diferença: {diferenca:+.2f}% ({diferenca_perc:+.1f}% vs. mediana)
• Posição: {avaliacao} (Percentil {posicao})
• P25: {row['P25_Setor']:.2f}% | P75: {row['P75_Setor']:.2f}%

"""
        
        # Recomendações
        relatorio += """
═══════════════════════════════════════════════════════════════════════════════════════════════════════════════

RECOMENDAÇÕES ESTRATÉGICAS BASEADAS NA ANÁLISE SETORIAL:

"""
        
        if acima_mercado >= total_indicadores * 0.6:
            relatorio += """
✅ POSIÇÃO COMPETITIVA FORTE:
A empresa demonstra performance superior na maioria dos indicadores setoriais.

ESTRATÉGIAS RECOMENDADAS:
• Manter as práticas operacionais que garantem a vantagem competitiva
• Considerar expansão de market share aproveitando a eficiência operacional
• Investir em inovação para sustentar a liderança
• Avaliar oportunidades de aquisições no setor

"""
        elif na_media + acima_mercado >= total_indicadores * 0.7:
            relatorio += """
⚖️ POSIÇÃO COMPETITIVA ADEQUADA:
A empresa está alinhada com os padrões setoriais na maioria dos indicadores.

ESTRATÉGIAS RECOMENDADAS:
• Identificar melhores práticas dos líderes setoriais
• Focar na melhoria dos indicadores abaixo da média
• Implementar benchmarking contínuo com concorrentes
• Buscar eficiências operacionais pontuais

"""
        else:
            relatorio += """
⚠️ POSIÇÃO COMPETITIVA DESAFIADORA:
A empresa apresenta indicadores abaixo da média setorial em vários aspectos.

ESTRATÉGIAS RECOMENDADAS:
• Implementar plano de reestruturação operacional urgente
• Revisar modelo de negócios e estratégias de pricing
• Considerar parcerias estratégicas ou joint ventures
• Focar na melhoria da eficiência operacional como prioridade

"""
        
        relatorio += """
═══════════════════════════════════════════════════════════════════════════════════════════════════════════════

NOTA METODOLÓGICA:
Esta análise utiliza benchmarks setoriais baseados em dados de mercado atualizados.
Os percentis (P25, Mediana, P75) representam a distribuição dos indicadores no setor.
A posição percentil indica em que quartil a empresa se encontra em relação aos pares.

═══════════════════════════════════════════════════════════════════════════════════════════════════════════════
"""
        
        return relatorio
    
    def listar_setores_disponiveis(self):
        """Lista todos os setores disponíveis para benchmarking"""
        setores = []
        for codigo, dados in self.benchmarks_setoriais.items():
            setores.append({
                'codigo': codigo,
                'nome': dados['nome'],
                'indicadores_disponiveis': len([k for k in dados.keys() if k != 'nome'])
            })
        
        return pd.DataFrame(setores)
    
    def calcular_score_setorial(self, comparacao_df):
        """Calcula um score geral da empresa no contexto setorial"""
        if comparacao_df.empty:
            return 0
        
        # Peso por tipo de indicador
        pesos = {
            'margem': 0.3,
            'retorno': 0.3,
            'liquidez': 0.2,
            'eficiencia': 0.2
        }
        
        score_total = 0
        peso_total = 0
        
        for _, row in comparacao_df.iterrows():
            indicador = row['Indicador'].lower()
            percentil = row['Posicao_Percentil']
            
            # Determinar peso do indicador
            if 'margem' in indicador:
                peso = pesos['margem']
            elif 'ro' in indicador or 'retorno' in indicador:
                peso = pesos['retorno']
            elif 'liquidez' in indicador:
                peso = pesos['liquidez']
            else:
                peso = pesos['eficiencia']
            
            score_total += percentil * peso
            peso_total += peso
        
        score_final = score_total / peso_total if peso_total > 0 else 0
        
        return {
            'score': score_final,
            'classificacao': self._classificar_score(score_final),
            'percentil_geral': score_final
        }
    
    def _classificar_score(self, score):
        """Classifica o score setorial"""
        if score >= 75:
            return "LÍDER SETORIAL"
        elif score >= 60:
            return "ACIMA DA MÉDIA"
        elif score >= 40:
            return "MÉDIA SETORIAL"
        elif score >= 25:
            return "ABAIXO DA MÉDIA"
        else:
            return "INFERIOR AO SETOR"
