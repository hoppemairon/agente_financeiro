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

st.set_page_config(
    page_title="Agente de Análise de Balanços", 
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🏦 Agente Especialista em Economia e Análise de Balanços")
st.markdown("---")

# Sidebar para configurações
with st.sidebar:
    st.header("⚙️ Configurações")
    empresa = st.text_input("Nome da Empresa:", value="Empresa XYZ")
    periodo = st.text_input("Período de Análise:", value="2024")
    analista = st.text_input("Nome do Analista:", value="")

# Abas principais
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Dados", "📈 Indicadores", "📝 Parecer", "🏢 Relatório Corporativo", "📋 Exportar"])

with tab1:
    st.header("Entrada de Dados Financeiros")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upload de arquivo
        uploaded_file = st.file_uploader(
            "Faça upload da planilha de balanço (Excel/CSV)", 
            type=["xlsx", "xls", "csv"],
            help="Carregue uma planilha com os dados do balanço patrimonial e DRE"
        )
        
        dados = None
        if uploaded_file:
            try:
                if uploaded_file.name.endswith(('.xlsx', '.xls')):
                    dados = pd.read_excel(uploaded_file)
                else:
                    dados = pd.read_csv(uploaded_file)
                st.success(f"Arquivo carregado: {uploaded_file.name}")
                
                # Formatar dados para exibição com padrão brasileiro
                dados_formatados = dados.copy()
                if 'Valor_Atual' in dados_formatados.columns:
                    dados_formatados['Valor_Atual'] = dados_formatados['Valor_Atual'].apply(formatar_numero_br)
                if 'Valor_Anterior' in dados_formatados.columns:
                    dados_formatados['Valor_Anterior'] = dados_formatados['Valor_Anterior'].apply(formatar_numero_br)
                
                st.dataframe(dados_formatados.head(), hide_index=True)
            except Exception as e:
                st.error(f"Erro ao carregar arquivo: {e}")
    
    with col2:
        st.info("💡 **Dica:** A planilha deve conter as seguintes colunas básicas:")
        st.markdown("""
        - Conta/Descrição
        - Valor Atual
        - Valor Anterior (opcional)
        - Tipo (Ativo, Passivo, Receita, etc.)
        """)
    
    if dados is None:
        st.markdown("### Ou insira os dados manualmente:")
        
        # Template de dados para inserção manual
        template_data = {
            'Conta': [
                'Caixa e Equivalentes',
                'Contas a Receber',
                'Estoque',
                'Ativo Circulante',
                'Imobilizado',
                'Ativo Total',
                'Fornecedores',
                'Passivo Circulante',
                'Patrimônio Líquido',
                'Receita Líquida',
                'Lucro Líquido'
            ],
            'Valor_Atual': [0] * 11,
            'Valor_Anterior': [0] * 11,
            'Tipo': [
                'Ativo', 'Ativo', 'Ativo', 'Ativo', 'Ativo', 'Ativo',
                'Passivo', 'Passivo', 'Patrimônio', 'Receita', 'Resultado'
            ]
        }
        
        dados = st.data_editor(
            pd.DataFrame(template_data),
            num_rows="dynamic",
            use_container_width=True,
            hide_index=True
        )

with tab2:
    if dados is not None and not dados.empty:
        st.header("📈 Indicadores Financeiros")
        
        # Calcular indicadores
        try:
            indicadores = calcular_indicadores(dados)
            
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
                vertical = analise_vertical(dados)
                # Formatar coluna de participação percentual brasileira
                if not vertical.empty:
                    vertical_formatada = vertical.copy()
                    vertical_formatada['Participacao_Percentual'] = vertical_formatada['Participacao_Percentual'].apply(formatar_percentual_br)
                    # Formatar valores monetários
                    if 'Valor_Atual' in vertical_formatada.columns:
                        vertical_formatada['Valor_Atual'] = vertical_formatada['Valor_Atual'].apply(formatar_numero_br)
                    st.dataframe(vertical_formatada, use_container_width=True, hide_index=True)
            
            # Análise Horizontal
            if 'Valor_Anterior' in dados.columns:
                st.subheader("📈 Análise Horizontal")
                horizontal = analise_horizontal(dados)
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
        st.warning("⚠️ Carregue os dados na aba 'Dados' para visualizar os indicadores.")

with tab3:
    if dados is not None and not dados.empty:
        st.header("📝 Parecer e Notas Explicativas")
        
        try:
            # Recalcular indicadores para o parecer
            indicadores = calcular_indicadores(dados)
            vertical = analise_vertical(dados)
            horizontal = analise_horizontal(dados) if 'Valor_Anterior' in dados.columns else None
            
            # Gerar parecer automático
            parecer_info = gerar_parecer_completo(indicadores, vertical, horizontal, empresa, periodo)
            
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

with tab4:
    if dados is not None and not dados.empty:
        st.header("🏢 Relatório Corporativo")
        st.markdown("*Relatório no padrão das grandes corporações listadas em bolsa*")
        
        try:
            # Recalcular indicadores para o relatório
            indicadores = calcular_indicadores(dados)
            
            # Gerar relatório corporativo
            relatorio_corporativo = gerar_relatorio_corporativo(dados, indicadores, empresa, periodo, analista)
            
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

with tab5:
    if dados is not None and not dados.empty:
        st.header("📋 Relatório Final")
        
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
