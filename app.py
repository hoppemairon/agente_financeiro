import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import locale
from finance_utils import (
    calcular_indicadores, 
    analise_vertical, 
    analise_horizontal,
    criar_graficos_indicadores
)
from parecer_utils import gerar_parecer_completo
from template_relatorio import gerar_relatorio_corporativo
from dre_analysis import AnalisadorDRE
from indicadores_avancados import IndicadoresAvancados
from analise_setorial import AnaliseSetorial
from api_financeira import criar_interface_api, verificar_dependencias

# Configuração da página - deve ser a primeira chamada do Streamlit
st.set_page_config(
    page_title="Agente Financeiro Avançado - Análise Corporativa", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado para métricas menores
st.markdown("""
<style>
    .metric-container {
        text-align: center; 
        padding: 10px; 
        background-color: #f0f2f6; 
        border-radius: 5px;
        margin: 5px 0;
    }
    .metric-label {
        margin: 0; 
        font-size: 12px; 
        color: #666;
        font-weight: normal;
    }
    .metric-value {
        margin: 0; 
        font-size: 18px; 
        font-weight: bold; 
        color: #000;
    }
</style>
""", unsafe_allow_html=True)

# Configurar locale para formato brasileiro
try:
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.1252')
    except:
        pass

def formatar_numero_br(valor):
    """Formata número no padrão brasileiro"""
    if pd.isna(valor):
        return "N/A"
    
    try:
        # Se for um número muito grande (valores monetários)
        if abs(valor) >= 1000000:
            return f"R$ {valor/1000000:,.2f} M".replace(',', 'X').replace('.', ',').replace('X', '.')
        elif abs(valor) >= 1000:
            return f"R$ {valor:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
        else:
            return f"{valor:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    except:
        return str(valor)

def formatar_percentual_br(valor):
    """Formata percentual no padrão brasileiro"""
    if pd.isna(valor):
        return "N/A"
    
    try:
        return f"{valor:,.2f}%".replace(',', 'X').replace('.', ',').replace('X', '.')
    except:
        return str(valor)

def formatar_dre_para_exibicao(dre_dados):
    """Formatar dados da DRE para exibição na interface"""
    if not isinstance(dre_dados, dict):
        return {}
    
    dre_formatada = {}
    for key, value in dre_dados.items():
        if isinstance(value, (int, float)):
            dre_formatada[key] = formatar_numero_br(value)
        else:
            dre_formatada[key] = str(value)
    
    return dre_formatada

st.title("🏦 Agente Especialista em Análise Financeira Corporativa")
st.markdown("*Sistema completo de análise integrada: Balanço Patrimonial + DRE + Benchmarking Setorial*")
st.markdown("---")

# Inicializar classes dos novos módulos
analisador_dre = AnalisadorDRE()
indicadores_avancados = IndicadoresAvancados()
analise_setorial = AnaliseSetorial()

# Sidebar expandido para configurações
with st.sidebar:
    st.header("⚙️ Configurações da Análise")
    empresa = st.text_input("Nome da Empresa:", value="Empresa XYZ")
    periodo = st.text_input("Período de Análise:", value="2024")
    analista = st.text_input("Nome do Analista:", value="")
    
    st.markdown("---")
    st.subheader("🏭 Análise Setorial")
    setores_disponiveis = analise_setorial.listar_setores_disponiveis()
    # Definir índice padrão para "agricultura"
    codigos_setores = setores_disponiveis['codigo'].tolist()
    indice_agricultura = codigos_setores.index('agricultura') if 'agricultura' in codigos_setores else 0
    
    setor_selecionado = st.selectbox(
        "Setor da Empresa:",
        options=codigos_setores,
        index=indice_agricultura,
        format_func=lambda x: setores_disponiveis[setores_disponiveis['codigo']==x]['nome'].iloc[0],
        help="Selecione o setor para comparação com benchmarks de mercado"
    )
    
    st.markdown("---")
    st.subheader("📊 Dados de Mercado (Opcional)")
    
    # Interface para API ou manual
    metodo_entrada = criar_interface_api()
    
    dados_mercado = {}
    
    # Verificar se deve usar dados da API
    if st.session_state.get('usar_dados_api', False) and 'dados_api' in st.session_state:
        st.success(f"📊 Usando dados de {st.session_state.get('empresa_api', 'empresa selecionada')} via API")
        dados_api = st.session_state['dados_api']
        dados_mercado = dados_api.get('mercado', {})
        
        # Exibir dados carregados com fonte menor
        col1, col2, col3 = st.columns(3)
        with col1:
            if dados_mercado.get('acoes_em_circulacao', 0) > 0:
                st.markdown(f"""
                <div class='metric-container'>
                    <p class='metric-label'>Ações em Circulação</p>
                    <p class='metric-value'>{dados_mercado['acoes_em_circulacao']/1e6:.1f}M</p>
                </div>
                """, unsafe_allow_html=True)
        with col2:
            if dados_mercado.get('preco_acao', 0) > 0:
                st.markdown(f"""
                <div class='metric-container'>
                    <p class='metric-label'>Preço da Ação</p>
                    <p class='metric-value'>R$ {dados_mercado['preco_acao']:.2f}</p>
                </div>
                """, unsafe_allow_html=True)
        with col3:
            if dados_mercado.get('valor_mercado', 0) > 0:
                st.markdown(f"""
                <div class='metric-container'>
                    <p class='metric-label'>Valor de Mercado</p>
                    <p class='metric-value'>R$ {dados_mercado['valor_mercado']/1e9:.1f}B</p>
                </div>
                """, unsafe_allow_html=True)
        
        # Opção para limpar dados da API
        if st.button("🗑️ Limpar Dados da API"):
            for key in ['dados_api', 'empresa_api', 'usar_dados_api']:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()
    
    elif metodo_entrada == "📝 Preenchimento Manual":
        # Interface manual original
        col1, col2 = st.columns(2)
        with col1:
            acoes_circulacao = st.number_input("Ações em Circulação (milhões):", min_value=0.0, value=0.0)
            if acoes_circulacao > 0:
                dados_mercado['acoes_em_circulacao'] = acoes_circulacao * 1000000
        with col2:
            preco_acao = st.number_input("Preço da Ação (R$):", min_value=0.0, value=0.0)
            if preco_acao > 0:
                dados_mercado['preco_acao'] = preco_acao

# Abas principais expandidas
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "📊 Dados", 
    "📈 Indicadores Básicos", 
    "🎯 Análise DRE", 
    "⚡ Indicadores Avançados",
    "🏭 Benchmarking Setorial",
    "📝 Parecer Técnico", 
    "🏢 Relatório Executivo",
    "📋 Exportação"
])

with tab1:
    st.header("📊 Entrada de Dados Financeiros Completos")
    
    # Verificar se temos dados da API
    dados_api_disponiveis = st.session_state.get('usar_dados_api', False) and 'dados_api' in st.session_state
    
    if dados_api_disponiveis:
        st.info(f"🔗 Dados da API disponíveis para {st.session_state.get('empresa_api', 'empresa selecionada')}")
        usar_api = st.checkbox("📊 Usar dados da API", value=True)
        
        if usar_api:
            dados_api = st.session_state['dados_api']
            dados_balanco = dados_api.get('balanco')
            dados_dre = dados_api.get('dre')
            
            if dados_balanco is not None:
                st.success("✅ Balanço Patrimonial carregado da API")
                st.dataframe(dados_balanco, hide_index=True)
            else:
                st.warning("⚠️ Dados do balanço não disponíveis na API")
                dados_balanco = None
                
            if dados_dre is not None:
                st.success("✅ DRE carregada da API")
                st.dataframe(dados_dre, hide_index=True)
            else:
                st.warning("⚠️ Dados da DRE não disponíveis na API")
                dados_dre = None
        else:
            dados_balanco = None
            dados_dre = None
    else:
        usar_api = False
        dados_balanco = None
        dados_dre = None
    
    if not usar_api:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💼 Balanço Patrimonial")
            balanco_file = st.file_uploader(
                "Upload Balanço Patrimonial", 
                type=["xlsx", "xls", "csv"],
                key="balanco",
                help="Carregue uma planilha com os dados do balanço patrimonial"
            )
            
            dados_balanco = None
            if balanco_file:
                try:
                    if balanco_file.name.endswith(('.xlsx', '.xls')):
                        dados_balanco = pd.read_excel(balanco_file)
                    else:
                        dados_balanco = pd.read_csv(balanco_file)
                    st.success(f"Balanço carregado: {balanco_file.name}")
                    
                    # Formatar dados para exibição
                    dados_balanco_formatados = dados_balanco.copy()
                    if 'Valor_Atual' in dados_balanco_formatados.columns:
                        dados_balanco_formatados['Valor_Atual'] = dados_balanco_formatados['Valor_Atual'].apply(formatar_numero_br)
                    if 'Valor_Anterior' in dados_balanco_formatados.columns:
                        dados_balanco_formatados['Valor_Anterior'] = dados_balanco_formatados['Valor_Anterior'].apply(formatar_numero_br)
                    
                    st.dataframe(dados_balanco_formatados.head(10), hide_index=True)
                except Exception as e:
                    st.error(f"Erro ao carregar balanço: {e}")
            
            if dados_balanco is None:
                st.markdown("### Template Balanço Patrimonial")
                template_balanco = {
                    'Conta': [
                        'Caixa e Equivalentes', 'Contas a Receber', 'Estoque',
                        'Ativo Circulante', 'Imobilizado', 'Ativo Total',
                        'Fornecedores', 'Passivo Circulante', 'Empréstimos LP',
                        'Passivo Total', 'Patrimônio Líquido'
                    ],
                    'Valor_Atual': [0] * 11,
                    'Valor_Anterior': [0] * 11,
                    'Tipo': [
                        'Ativo', 'Ativo', 'Ativo', 'Ativo', 'Ativo', 'Ativo',
                        'Passivo', 'Passivo', 'Passivo', 'Passivo', 'Patrimônio'
                    ]
                }
                dados_balanco = st.data_editor(
                    pd.DataFrame(template_balanco),
                    num_rows="dynamic",
                    use_container_width=True,
                    hide_index=True,
                    key="editor_balanco"
                )
        
        with col2:
            st.subheader("💰 Demonstração do Resultado (DRE)")
            dre_file = st.file_uploader(
                "Upload DRE", 
                type=["xlsx", "xls", "csv"],
                key="dre",
                help="Carregue uma planilha com os dados da DRE"
            )
            
            dados_dre = None
            if dre_file:
                try:
                    if dre_file.name.endswith(('.xlsx', '.xls')):
                        dados_dre = pd.read_excel(dre_file)
                    else:
                        dados_dre = pd.read_csv(dre_file)
                    st.success(f"DRE carregada: {dre_file.name}")
                    
                    # Formatar dados para exibição
                    dados_dre_formatados = dados_dre.copy()
                    if 'Valor_Atual' in dados_dre_formatados.columns:
                        dados_dre_formatados['Valor_Atual'] = dados_dre_formatados['Valor_Atual'].apply(formatar_numero_br)
                    if 'Valor_Anterior' in dados_dre_formatados.columns:
                        dados_dre_formatados['Valor_Anterior'] = dados_dre_formatados['Valor_Anterior'].apply(formatar_numero_br)
                    
                    st.dataframe(dados_dre_formatados.head(10), hide_index=True)
                except Exception as e:
                    st.error(f"Erro ao carregar DRE: {e}")
            
            if dados_dre is None:
                st.markdown("### Template DRE")
                template_dre = {
                    'Conta': [
                        'Receita Bruta', 'Deduções de Vendas', 'Receita Líquida',
                        'CPV', 'Lucro Bruto', 'Despesas de Vendas',
                        'Despesas Administrativas', 'Despesas Operacionais',
                        'EBITDA', 'Depreciação', 'EBIT',
                        'Despesas Financeiras', 'Receitas Financeiras', 'Lucro Líquido'
                    ],
                    'Valor_Atual': [0] * 14,
                    'Valor_Anterior': [0] * 14
                }
                dados_dre = st.data_editor(
                    pd.DataFrame(template_dre),
                    num_rows="dynamic",
                    use_container_width=True,
                    hide_index=True,
                    key="editor_dre"
                )
    
    # Validação dos dados
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        if dados_balanco is not None and not dados_balanco.empty:
            st.success("✅ Balanço Patrimonial carregado")
        else:
            st.warning("⚠️ Balanço Patrimonial pendente")
    
    with col2:
        if dados_dre is not None and not dados_dre.empty:
            st.success("✅ DRE carregada")
        else:
            st.warning("⚠️ DRE pendente")
    
    with col3:
        if (dados_balanco is not None and not dados_balanco.empty and 
            dados_dre is not None and not dados_dre.empty):
            st.success("🎯 Análise completa disponível")
        else:
            st.info("📋 Carregue ambos os demonstrativos para análise completa")

with tab2:
    if (dados_balanco is not None and not dados_balanco.empty):
        st.header("📈 Indicadores Financeiros Básicos")
        
        # Calcular indicadores básicos (compatibilidade com sistema anterior)
        try:
            indicadores = calcular_indicadores(dados_balanco)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔍 Indicadores de Liquidez")
                # Formatar liquidez com padrão brasileiro
                liquidez_formatada = indicadores['liquidez'].copy()
                liquidez_formatada['Valor'] = liquidez_formatada['Valor'].apply(formatar_numero_br)
                st.dataframe(liquidez_formatada, use_container_width=True, hide_index=True)
                
                st.subheader("💰 Indicadores de Rentabilidade")
                # Formatar os valores de rentabilidade como porcentagem brasileira
                rentabilidade_formatada = indicadores['rentabilidade'].copy()
                rentabilidade_formatada['Valor (%)'] = rentabilidade_formatada['Valor (%)'].apply(formatar_percentual_br)
                st.dataframe(rentabilidade_formatada, use_container_width=True, hide_index=True)
            
            with col2:
                st.subheader("⚖️ Indicadores de Alavancagem")
                # Formatar os valores de alavancagem como porcentagem brasileira
                alavancagem_formatada = indicadores['alavancagem'].copy()
                alavancagem_formatada['Valor (%)'] = alavancagem_formatada['Valor (%)'].apply(formatar_percentual_br)
                st.dataframe(alavancagem_formatada, use_container_width=True, hide_index=True)
                
                st.subheader("📊 Análise Vertical")
                vertical = analise_vertical(dados_balanco)
                # Formatar coluna de participação percentual brasileira
                if not vertical.empty:
                    vertical_formatada = vertical.copy()
                    vertical_formatada['Participacao_Percentual'] = vertical_formatada['Participacao_Percentual'].apply(formatar_percentual_br)
                    # Formatar valores monetários
                    if 'Valor_Atual' in vertical_formatada.columns:
                        vertical_formatada['Valor_Atual'] = vertical_formatada['Valor_Atual'].apply(formatar_numero_br)
                    st.dataframe(vertical_formatada, use_container_width=True, hide_index=True)
            
            # Análise Horizontal
            if 'Valor_Anterior' in dados_balanco.columns:
                st.subheader("📈 Análise Horizontal")
                horizontal = analise_horizontal(dados_balanco)
                if not horizontal.empty:
                    # Formatar coluna de variação percentual brasileira
                    horizontal_formatada = horizontal.copy()
                    horizontal_formatada['Variacao_Percentual'] = horizontal_formatada['Variacao_Percentual'].apply(formatar_percentual_br)
                    # Formatar valores monetários
                    if 'Valor_Atual' in horizontal_formatada.columns:
                        horizontal_formatada['Valor_Atual'] = horizontal_formatada['Valor_Atual'].apply(formatar_numero_br)
                    if 'Valor_Anterior' in horizontal_formatada.columns:
                        horizontal_formatada['Valor_Anterior'] = horizontal_formatada['Valor_Anterior'].apply(formatar_numero_br)
                    st.dataframe(horizontal_formatada, use_container_width=True, hide_index=True)
            
            # Gráficos
            st.subheader("📊 Visualizações")
            graficos = criar_graficos_indicadores(indicadores)
            for titulo, grafico in graficos.items():
                st.plotly_chart(grafico, use_container_width=True)
                
        except Exception as e:
            st.error(f"Erro ao calcular indicadores: {e}")
    else:
        st.warning("⚠️ Carregue os dados do balanço na aba 'Dados' para visualizar os indicadores básicos.")

with tab3:
    st.header("🎯 Análise Completa da DRE")
    
    if dados_dre is not None and not dados_dre.empty:
        try:
            # Processar dados da DRE
            dre_processada = analisador_dre.processar_dados_dre(dados_dre)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("� Estrutura da DRE")
                dre_formatada = formatar_dre_para_exibicao(dre_processada)
                
                # Exibir DRE estruturada
                dre_display = []
                for chave, valor in dre_formatada.items():
                    nome_limpo = chave.replace('_', ' ').title()
                    dre_display.append({'Item': nome_limpo, 'Valor': valor})
                
                st.dataframe(pd.DataFrame(dre_display), hide_index=True, use_container_width=True)
                
                st.subheader("📈 Análise Vertical da DRE")
                analise_vertical_dre = analisador_dre.analise_vertical_dre(dre_processada)
                if not analise_vertical_dre.empty:
                    # Formatar análise vertical
                    analise_vertical_dre['Valor'] = analise_vertical_dre['Valor'].apply(formatar_numero_br)
                    analise_vertical_dre['Participacao_Percentual'] = analise_vertical_dre['Participacao_Percentual'].apply(formatar_percentual_br)
                    st.dataframe(analise_vertical_dre, hide_index=True, use_container_width=True)
            
            with col2:
                st.subheader("💡 Indicadores de Rentabilidade DRE")
                
                # Calcular indicadores específicos da DRE
                indicadores_dre = analisador_dre.calcular_indicadores_dre(dre_processada)
                
                # Exibir indicadores em cards
                col2a, col2b = st.columns(2)
                
                with col2a:
                    if 'margem_bruta' in indicadores_dre:
                        st.metric("Margem Bruta", f"{indicadores_dre['margem_bruta']:.2f}%".replace('.', ','))
                    if 'margem_ebitda' in indicadores_dre:
                        st.metric("Margem EBITDA", f"{indicadores_dre['margem_ebitda']:.2f}%".replace('.', ','))
                    if 'margem_liquida' in indicadores_dre:
                        st.metric("Margem Líquida", f"{indicadores_dre['margem_liquida']:.2f}%".replace('.', ','))
                
                with col2b:
                    if 'participacao_cpv' in indicadores_dre:
                        st.metric("Participação CPV", f"{indicadores_dre['participacao_cpv']:.2f}%".replace('.', ','))
                    if 'participacao_desp_operacionais' in indicadores_dre:
                        st.metric("Desp. Operacionais", f"{indicadores_dre['participacao_desp_operacionais']:.2f}%".replace('.', ','))
                    if 'cobertura_juros' in indicadores_dre:
                        cobertura = indicadores_dre['cobertura_juros']
                        if cobertura == float('inf'):
                            st.metric("Cobertura de Juros", "∞")
                        else:
                            st.metric("Cobertura de Juros", f"{cobertura:.2f}x".replace('.', ','))
                
                # Análise horizontal da DRE (se período anterior disponível)
                if 'Valor_Anterior' in dados_dre.columns:
                    st.subheader("📊 Evolução Temporal DRE")
                    # Para implementação futura com período anterior
                    st.info("Análise horizontal da DRE em desenvolvimento")
            
        except Exception as e:
            st.error(f"Erro na análise da DRE: {e}")
    else:
        st.warning("⚠️ Carregue os dados da DRE na aba 'Dados' para visualizar a análise completa.")

with tab4:
    st.header("⚡ Indicadores Financeiros Avançados")
    
    if (dados_balanco is not None and not dados_balanco.empty and 
        dados_dre is not None and not dados_dre.empty):
        
        try:
            # Processar DRE para integração
            dre_processada = analisador_dre.processar_dados_dre(dados_dre)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.subheader("💧 Liquidez Avançada")
                liquidez_avancada = indicadores_avancados.calcular_liquidez_avancada(dados_balanco)
                if not liquidez_avancada.empty:
                    # Formatar valores
                    liquidez_display = liquidez_avancada.copy()
                    liquidez_display['Valor'] = liquidez_display['Valor'].apply(
                        lambda x: formatar_numero_br(x) if abs(x) >= 1000 else f"{x:.2f}".replace('.', ',')
                    )
                    st.dataframe(liquidez_display, use_container_width=True, hide_index=True)
            
            with col2:
                st.subheader("📈 Rentabilidade Completa")
                rentabilidade_completa = indicadores_avancados.calcular_rentabilidade_completa(dados_balanco, dre_processada)
                if not rentabilidade_completa.empty:
                    # Formatar valores
                    rentabilidade_display = rentabilidade_completa.copy()
                    rentabilidade_display['Valor'] = rentabilidade_display['Valor'].apply(
                        lambda x: f"{x:.2f}%".replace('.', ',') if 'Valor (%)' not in rentabilidade_display.columns else formatar_numero_br(x)
                    )
                    st.dataframe(rentabilidade_display, use_container_width=True, hide_index=True)
            
            with col3:
                st.subheader("⚖️ Alavancagem Avançada")
                alavancagem_avancada = indicadores_avancados.calcular_alavancagem_avancada(dados_balanco, dre_processada)
                if not alavancagem_avancada.empty:
                    # Formatar valores
                    alavancagem_display = alavancagem_avancada.copy()
                    alavancagem_display['Valor'] = alavancagem_display['Valor'].apply(
                        lambda x: f"{x:.2f}%".replace('.', ',') if x > 100 or x < -100 or ('vezes' in str(alavancagem_display.iloc[0]['Indicador'])) else f"{x:.2f}".replace('.', ',')
                    )
                    st.dataframe(alavancagem_display, use_container_width=True, hide_index=True)
            
            # Segunda linha de indicadores
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("⚡ Eficiência Operacional")
                eficiencia = indicadores_avancados.calcular_eficiencia_operacional(dados_balanco, dre_processada)
                if not eficiencia.empty:
                    # Formatar valores
                    eficiencia_display = eficiencia.copy()
                    eficiencia_display['Valor'] = eficiencia_display['Valor'].apply(
                        lambda x: f"{x:.1f} dias".replace('.', ',') if 'dias' in str(x) or x > 10 else f"{x:.2f}".replace('.', ',')
                    )
                    st.dataframe(eficiencia_display, use_container_width=True, hide_index=True)
            
            with col2:
                st.subheader("📊 Múltiplos de Valuation")
                multiplos = indicadores_avancados.calcular_multiplos_valuation(
                    dados_balanco, dre_processada, dados_mercado if dados_mercado else None
                )
                if not multiplos.empty:
                    # Formatar valores
                    multiplos_display = multiplos.copy()
                    multiplos_display['Valor'] = multiplos_display['Valor'].apply(
                        lambda x: f"{x:.2f}".replace('.', ',')
                    )
                    st.dataframe(multiplos_display, use_container_width=True, hide_index=True)
                else:
                    st.info("💡 Adicione dados de mercado no sidebar para ver múltiplos de valuation")
            
        except Exception as e:
            st.error(f"Erro no cálculo de indicadores avançados: {e}")
    else:
        st.warning("⚠️ Carregue os dados de balanço e DRE para visualizar indicadores avançados.")

with tab5:
    st.header("🏭 Benchmarking Setorial")
    
    if (dados_balanco is not None and not dados_balanco.empty):
        try:
            # Calcular indicadores básicos para comparação
            indicadores = calcular_indicadores(dados_balanco)
            
            # Combinar todos os indicadores em um DataFrame
            indicadores_completos = pd.concat([
                indicadores['liquidez'],
                indicadores['rentabilidade'], 
                indicadores['alavancagem']
            ], ignore_index=True)
            
            # Realizar comparação setorial
            comparacao_setorial = analise_setorial.comparar_com_setor(indicadores_completos, setor_selecionado)
            
            if comparacao_setorial is not None and not comparacao_setorial.empty:
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.subheader(f"📊 Comparação com Setor: {setores_disponiveis[setores_disponiveis['codigo']==setor_selecionado]['nome'].iloc[0]}")
                    
                    # Formatar tabela de comparação
                    comparacao_display = comparacao_setorial.copy()
                    for col in ['Valor_Empresa', 'P25_Setor', 'Mediana_Setor', 'P75_Setor', 'Referencia_Setor']:
                        if col in comparacao_display.columns:
                            comparacao_display[col] = comparacao_display[col].apply(lambda x: f"{x:.2f}".replace('.', ','))
                    
                    st.dataframe(comparacao_display, use_container_width=True, hide_index=True)
                
                with col2:
                    st.subheader("🎯 Score Setorial")
                    score_setorial = analise_setorial.calcular_score_setorial(comparacao_setorial)
                    
                    st.metric("Score Geral", f"{score_setorial['score']:.1f}".replace('.', ','))
                    st.metric("Classificação", score_setorial['classificacao'])
                    st.metric("Percentil Geral", f"{score_setorial['percentil_geral']:.0f}%")
                
                # Gráfico de comparação setorial
                st.subheader("📈 Visualização Comparativa")
                grafico_benchmark = analise_setorial.gerar_grafico_benchmark(comparacao_setorial, empresa)
                if grafico_benchmark:
                    st.plotly_chart(grafico_benchmark, use_container_width=True)
                
                # Relatório setorial
                with st.expander("📋 Relatório Setorial Detalhado", expanded=False):
                    relatorio_setorial = analise_setorial.gerar_relatorio_setorial(
                        comparacao_setorial, setor_selecionado, empresa
                    )
                    st.text(relatorio_setorial)
            
            else:
                st.warning("⚠️ Não foi possível realizar a comparação setorial. Verifique se os indicadores estão calculados corretamente.")
        
        except Exception as e:
            st.error(f"Erro na análise setorial: {e}")
    else:
        st.warning("⚠️ Carregue os dados de balanço para realizar o benchmarking setorial.")

with tab6:
    st.header("📝 Parecer Técnico")
    
    if (dados_balanco is not None and not dados_balanco.empty):
        try:
            # Recalcular indicadores para o parecer
            indicadores = calcular_indicadores(dados_balanco)
            vertical = analise_vertical(dados_balanco)
            horizontal = analise_horizontal(dados_balanco) if 'Valor_Anterior' in dados_balanco.columns else None
            
            # Gerar parecer automático
            parecer_info = gerar_parecer_completo(indicadores, vertical, horizontal, empresa, periodo, setor_selecionado)
            
            col1, col2 = st.columns([3, 2])
            
            with col1:
                st.subheader("✏️ Editar Parecer")
                parecer_editado = st.text_area(
                    "Parecer Técnico:",
                    value=parecer_info['parecer'],
                    height=300,
                    help="Edite o parecer conforme necessário"
                )
                
                st.subheader("📋 Editar Notas Explicativas")
                notas_editadas = st.text_area(
                    "Notas e Ressalvas:",
                    value=parecer_info['notas'],
                    height=200,
                    help="Adicione ou edite as notas explicativas"
                )
            
            with col2:
                st.subheader("⚠️ Ressalvas Identificadas")
                for ressalva in parecer_info['ressalvas']:
                    st.warning(ressalva)
                
                st.subheader("✅ Pontos Positivos")
                for ponto in parecer_info['pontos_positivos']:
                    st.success(ponto)
            
            # Salvar alterações na sessão
            if 'parecer_final' not in st.session_state:
                st.session_state.parecer_final = parecer_editado
                st.session_state.notas_final = notas_editadas
            else:
                st.session_state.parecer_final = parecer_editado
                st.session_state.notas_final = notas_editadas
                
        except Exception as e:
            st.error(f"Erro ao gerar parecer: {e}")
    else:
        st.warning("⚠️ Carregue os dados para gerar o parecer.")

with tab7:
    st.header("🏢 Relatório Executivo")
    
    if (dados_balanco is not None and not dados_balanco.empty):
        st.markdown("*Relatório no padrão das grandes corporações listadas em bolsa*")
        
        try:
            # Recalcular indicadores para o relatório
            indicadores = calcular_indicadores(dados_balanco)
            
            # Gerar relatório corporativo
            relatorio_corporativo = gerar_relatorio_corporativo(dados_balanco, indicadores, empresa, periodo, analista)
            
            # Mostrar relatório com formatação especial
            st.text(relatorio_corporativo)
            
            # Botão para copiar o relatório
            if st.button("📋 Copiar Relatório Corporativo", type="primary"):
                st.code(relatorio_corporativo, language=None)
                st.success("Relatório pronto para copiar! Use Ctrl+A para selecionar tudo e Ctrl+C para copiar.")
            
        except Exception as e:
            st.error(f"Erro ao gerar relatório corporativo: {e}")
    else:
        st.warning("⚠️ Carregue os dados para gerar o relatório corporativo.")

with tab8:
    st.header("📋 Exportação de Relatórios")
    
    if (dados_balanco is not None and not dados_balanco.empty):
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.subheader("📊 Resumo da Análise")
            
            # Preview do relatório
            if 'parecer_final' in st.session_state:
                with st.expander("👁️ Visualizar Relatório Completo", expanded=True):
                    st.markdown(f"**Empresa:** {empresa}")
                    st.markdown(f"**Período:** {periodo}")
                    st.markdown(f"**Analista:** {analista}")
                    st.markdown("---")
                    st.markdown("### Parecer Técnico")
                    st.write(st.session_state.parecer_final)
                    st.markdown("### Notas Explicativas")
                    st.write(st.session_state.notas_final)
            else:
                st.info("Complete o parecer na aba 'Parecer Técnico' para visualizar o relatório final.")
        
        with col2:
            st.subheader("⬇️ Exportar")
            
            formato = st.selectbox("Formato:", ["PDF", "Word", "Excel"])
            
            if st.button("📁 Gerar Relatório", type="primary"):
                # Placeholder para exportação
                st.success(f"Relatório em {formato} gerado com sucesso!")
                st.info("🔧 Funcionalidade de exportação em desenvolvimento")
            
            st.markdown("---")
            st.subheader("🤖 IA - Segunda Opinião")
            if st.button("🧠 Solicitar Análise IA"):
                st.info("🔧 Integração com IA em desenvolvimento")
    else:
        st.warning("⚠️ Complete a análise nas abas anteriores para gerar o relatório.")

# Footer
st.markdown("---")
st.markdown("*Desenvolvido para análise profissional de demonstrações financeiras*")
