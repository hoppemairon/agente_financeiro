"""
Módulo de Integração com APIs Financeiras
Busca dados de empresas listadas na bolsa através de APIs públicas
"""
import pandas as pd
import streamlit as st

try:
    import yfinance as yf
    YF_DISPONIVEL = True
except ImportError:
    YF_DISPONIVEL = False

class APIFinanceira:
    """Classe para integração com APIs de dados financeiros"""
    
    def __init__(self):
        self.empresas_brasileiras = {
            'SLC Agrícola': 'SLCE3.SA',
            'Rumo': 'RAIL3.SA',
            'Vale': 'VALE3.SA',
            'Petrobras': 'PETR4.SA',
            'Itaú': 'ITUB4.SA',
            'Bradesco': 'BBDC4.SA',
            'Ambev': 'ABEV3.SA',
            'JBS': 'JBSS3.SA',
            'BRF': 'BRFS3.SA',
            'Marfrig': 'MRFG3.SA',
            'Minerva': 'BEEF3.SA',
            'Suzano': 'SUZB3.SA',
            'Klabin': 'KLBN11.SA',
            'Fibria': 'FIBR3.SA',
            'Gerdau': 'GGBR4.SA',
            'CSN': 'CSNA3.SA',
            'Usiminas': 'USIM5.SA',
            'Magazine Luiza': 'MGLU3.SA',
            'Via Varejo': 'VIIA3.SA',
            'Lojas Renner': 'LREN3.SA',
            'Natura': 'NTCO3.SA',
            'Weg': 'WEGE3.SA',
            'Embraer': 'EMBR3.SA'
        }
    
    def listar_empresas_disponiveis(self):
        """Lista empresas disponíveis para busca"""
        return list(self.empresas_brasileiras.keys())
    
    def buscar_dados_empresa(self, nome_empresa):
        """Busca dados financeiros básicos da empresa"""
        if not YF_DISPONIVEL:
            return None, "Biblioteca yfinance não está disponível"
            
        try:
            if nome_empresa not in self.empresas_brasileiras:
                return None, f"Empresa {nome_empresa} não encontrada na base de dados"
            
            ticker = self.empresas_brasileiras[nome_empresa]
            
            # Buscar dados via yfinance
            empresa = yf.Ticker(ticker)
            
            # Informações básicas
            info = empresa.info
            
            # Dados financeiros
            dados = {
                'empresa': nome_empresa,
                'ticker': ticker,
                'setor': info.get('sector', 'N/A'),
                'industria': info.get('industry', 'N/A'),
                'preco_atual': info.get('currentPrice', 0),
                'acoes_em_circulacao': info.get('sharesOutstanding', 0),
                'valor_mercado': info.get('marketCap', 0),
                'receita_ttm': info.get('totalRevenue', 0),
                'lucro_liquido_ttm': info.get('netIncomeToCommon', 0),
                'patrimonio_liquido': info.get('totalStockholderEquity', 0),
                'ativo_total': info.get('totalAssets', 0),
                'divida_total': info.get('totalDebt', 0),
                'caixa_equivalentes': info.get('totalCash', 0),
                'roe': info.get('returnOnEquity', 0),
                'roa': info.get('returnOnAssets', 0),
                'margem_lucro': info.get('profitMargins', 0),
                'p_l': info.get('trailingPE', 0),
                'ev_ebitda': info.get('enterpriseToEbitda', 0),
                'dividend_yield': info.get('dividendYield', 0)
            }
            
            return dados, "Dados obtidos com sucesso"
            
        except Exception as e:
            return None, f"Erro ao buscar dados: {str(e)}"
    
    def buscar_dados_balanco(self, nome_empresa):
        """Busca dados do balanço patrimonial"""
        if not YF_DISPONIVEL:
            return None, "Biblioteca yfinance não está disponível"
            
        try:
            if nome_empresa not in self.empresas_brasileiras:
                return None, f"Empresa {nome_empresa} não encontrada"
            
            ticker = self.empresas_brasileiras[nome_empresa]
            empresa = yf.Ticker(ticker)
            
            # Buscar balanço patrimonial
            balance_sheet = empresa.balance_sheet
            
            if balance_sheet.empty:
                return None, "Dados de balanço não disponíveis"
            
            # Pegar dados mais recentes (primeira coluna)
            dados_recentes = balance_sheet.iloc[:, 0]
            
            # Mapeamento de contas principais
            balanco = {
                'ATIVO CIRCULANTE': dados_recentes.get('Current Assets', 0),
                'ATIVO NÃO CIRCULANTE': dados_recentes.get('Total Assets', 0) - dados_recentes.get('Current Assets', 0),
                'ATIVO TOTAL': dados_recentes.get('Total Assets', 0),
                'PASSIVO CIRCULANTE': dados_recentes.get('Current Liabilities', 0),
                'PASSIVO NÃO CIRCULANTE': dados_recentes.get('Total Liab', 0) - dados_recentes.get('Current Liabilities', 0),
                'PATRIMÔNIO LÍQUIDO': dados_recentes.get('Total Stockholder Equity', 0),
                'PASSIVO TOTAL + PL': dados_recentes.get('Total Assets', 0)
            }
            
            return balanco, "Balanço obtido com sucesso"
            
        except Exception as e:
            return None, f"Erro ao buscar balanço: {str(e)}"
    
    def buscar_dados_dre(self, nome_empresa):
        """Busca dados da DRE"""
        if not YF_DISPONIVEL:
            return None, "Biblioteca yfinance não está disponível"
            
        try:
            if nome_empresa not in self.empresas_brasileiras:
                return None, f"Empresa {nome_empresa} não encontrada"
            
            ticker = self.empresas_brasileiras[nome_empresa]
            empresa = yf.Ticker(ticker)
            
            # Buscar DRE
            income_stmt = empresa.financials
            
            if income_stmt.empty:
                return None, "Dados de DRE não disponíveis"
            
            # Pegar dados mais recentes
            dados_recentes = income_stmt.iloc[:, 0]
            
            # Mapeamento de contas da DRE
            dre = {
                'RECEITA LÍQUIDA': dados_recentes.get('Total Revenue', 0),
                'CUSTO DOS PRODUTOS VENDIDOS': abs(dados_recentes.get('Cost Of Revenue', 0)),
                'LUCRO BRUTO': dados_recentes.get('Gross Profit', 0),
                'DESPESAS OPERACIONAIS': abs(dados_recentes.get('Operating Expense', 0) - abs(dados_recentes.get('Cost Of Revenue', 0))),
                'EBITDA': dados_recentes.get('EBITDA', 0),
                'LUCRO OPERACIONAL': dados_recentes.get('Operating Income', 0),
                'RESULTADO FINANCEIRO': dados_recentes.get('Interest Expense', 0),
                'LUCRO ANTES DO IR': dados_recentes.get('Income Before Tax', 0),
                'LUCRO LÍQUIDO': dados_recentes.get('Net Income', 0)
            }
            
            return dre, "DRE obtida com sucesso"
            
        except Exception as e:
            return None, f"Erro ao buscar DRE: {str(e)}"
    
    def formatar_dados_para_analise(self, dados_empresa, balanco=None, dre=None):
        """Formata os dados para usar no sistema de análise"""
        try:
            # Criar estrutura compatível com o sistema atual
            dados_formatados = {}
            
            if balanco:
                dados_formatados['balanco'] = pd.DataFrame([balanco])
            
            if dre:
                dados_formatados['dre'] = pd.DataFrame([dre])
            
            # Dados de mercado
            dados_formatados['mercado'] = {
                'preco_acao': dados_empresa.get('preco_atual', 0),
                'acoes_em_circulacao': dados_empresa.get('acoes_em_circulacao', 0),
                'valor_mercado': dados_empresa.get('valor_mercado', 0)
            }
            
            return dados_formatados, "Dados formatados com sucesso"
            
        except Exception as e:
            return None, f"Erro ao formatar dados: {str(e)}"

def criar_interface_api():
    """Cria interface para busca de dados via API"""
    # Verificar se yfinance está disponível (dentro da função)
    if not YF_DISPONIVEL:
        st.warning("⚠️ Biblioteca yfinance não está instalada. Funcionalidade de API limitada.")
        return "📝 Preenchimento Manual"
    
    api = APIFinanceira()
    
    st.subheader("🔗 Buscar Dados via API")
    
    # Método de entrada
    metodo = st.radio(
        "Como deseja inserir os dados?",
        ["📝 Preenchimento Manual", "🔍 Buscar via API"],
        horizontal=True
    )
    
    if metodo == "🔍 Buscar via API":
        col1, col2 = st.columns([2, 1])
        
        with col1:
            empresa_selecionada = st.selectbox(
                "Selecione a empresa:",
                ["Selecione..."] + api.listar_empresas_disponiveis(),
                help="Empresas disponíveis na base de dados da API"
            )
        
        with col2:
            buscar = st.button("🔍 Buscar Dados", type="primary")
        
        if buscar and empresa_selecionada != "Selecione...":
            with st.spinner(f"Buscando dados de {empresa_selecionada}..."):
                # Buscar dados básicos
                dados_empresa, msg_empresa = api.buscar_dados_empresa(empresa_selecionada)
                
                if dados_empresa:
                    st.success(f"✅ {msg_empresa}")
                    
                    # Exibir informações básicas com fonte menor
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(f"""
                        <div class='metric-container'>
                            <p class='metric-label'>Preço Atual</p>
                            <p class='metric-value'>R$ {dados_empresa.get('preco_atual', 0):.2f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    with col2:
                        st.markdown(f"""
                        <div class='metric-container'>
                            <p class='metric-label'>Valor de Mercado</p>
                            <p class='metric-value'>R$ {dados_empresa.get('valor_mercado', 0)/1e9:.1f}B</p>
                        </div>
                        """, unsafe_allow_html=True)
                    with col3:
                        st.markdown(f"""
                        <div class='metric-container'>
                            <p class='metric-label'>P/L</p>
                            <p class='metric-value'>{dados_empresa.get('p_l', 0):.1f}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Buscar balanço e DRE
                    st.info("🔄 Buscando demonstrações financeiras...")
                    balanco, msg_balanco = api.buscar_dados_balanco(empresa_selecionada)
                    dre, msg_dre = api.buscar_dados_dre(empresa_selecionada)
                    
                    if balanco and dre:
                        st.success("✅ Demonstrações financeiras obtidas!")
                        
                        # Salvar dados na sessão
                        dados_formatados, msg_format = api.formatar_dados_para_analise(
                            dados_empresa, balanco, dre
                        )
                        
                        if dados_formatados:
                            st.session_state['dados_api'] = dados_formatados
                            st.session_state['empresa_api'] = empresa_selecionada
                            st.success("📊 Dados prontos para análise!")
                            
                            # Botão para usar os dados
                            if st.button("📈 Usar Estes Dados na Análise"):
                                st.session_state['usar_dados_api'] = True
                                st.rerun()
                        else:
                            st.error(f"❌ {msg_format}")
                    else:
                        st.warning("⚠️ Algumas demonstrações não puderam ser obtidas")
                        if balanco:
                            st.info(f"Balanço: {msg_balanco}")
                        if dre:
                            st.info(f"DRE: {msg_dre}")
                else:
                    st.error(f"❌ {msg_empresa}")
    
    return metodo

# Função para instalar dependências necessárias
def verificar_dependencias():
    """Verifica se dependências estão disponíveis"""
    return YF_DISPONIVEL
