import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import os

def criar_modelos_excel():
    """Criar modelos Excel profissionais para importação de dados"""
    
    # Dados do Balanço Patrimonial
    dados_balanco = {
        'Conta': [
            'ATIVO CIRCULANTE',
            'Caixa e Equivalentes de Caixa',
            'Aplicações Financeiras',
            'Contas a Receber',
            'Estoques',
            'Despesas Antecipadas',
            'Outros Ativos Circulantes',
            '',
            'ATIVO NÃO CIRCULANTE',
            'Realizável a Longo Prazo',
            'Investimentos',
            'Imobilizado',
            'Intangível',
            '',
            'ATIVO TOTAL',
            '',
            'PASSIVO CIRCULANTE',
            'Fornecedores',
            'Empréstimos e Financiamentos',
            'Obrigações Trabalhistas',
            'Obrigações Tributárias',
            'Dividendos a Pagar',
            'Outras Obrigações',
            '',
            'PASSIVO NÃO CIRCULANTE',
            'Empréstimos e Financiamentos',
            'Provisões',
            'Outras Obrigações',
            '',
            'PATRIMÔNIO LÍQUIDO',
            'Capital Social',
            'Reservas de Capital',
            'Reservas de Lucros',
            'Lucros Acumulados'
        ],
        'Valor_Atual': [
            1500000, 250000, 150000, 400000, 350000, 50000, 300000, '',
            2800000, 200000, 100000, 2200000, 300000, '',
            4300000, '',
            800000, 300000, 200000, 120000, 80000, 50000, 50000, '',
            1200000, 900000, 150000, 150000, '',
            2300000, 1500000, 200000, 450000, 150000
        ],
        'Valor_Anterior': [
            1400000, 200000, 120000, 380000, 320000, 45000, 335000, '',
            2600000, 180000, 95000, 2100000, 225000, '',
            4000000, '',
            750000, 280000, 190000, 115000, 75000, 45000, 45000, '',
            1100000, 850000, 140000, 110000, '',
            2150000, 1500000, 200000, 350000, 100000
        ]
    }
    
    # Dados da DRE
    dados_dre = {
        'Conta': [
            'Receita Bruta',
            'Deduções da Receita Bruta',
            'RECEITA LÍQUIDA',
            '',
            'Custo dos Produtos Vendidos',
            'LUCRO BRUTO',
            '',
            'DESPESAS OPERACIONAIS',
            'Despesas Comerciais',
            'Despesas Administrativas', 
            'Despesas Gerais',
            '',
            'EBITDA',
            'Depreciação e Amortização',
            'EBIT',
            '',
            'RESULTADO FINANCEIRO',
            'Receitas Financeiras',
            'Despesas Financeiras',
            '',
            'RESULTADO ANTES DO IR',
            'Imposto de Renda',
            'Contribuição Social',
            '',
            'LUCRO LÍQUIDO'
        ],
        'Valor_Atual': [
            5000000, -500000, 4500000, '',
            -2700000, 1800000, '',
            -900000, -450000, -300000, -150000, '',
            900000, -200000, 700000, '',
            -100000, 50000, -150000, '',
            600000, -120000, -60000, '',
            420000
        ],
        'Valor_Anterior': [
            4500000, -450000, 4050000, '',
            -2430000, 1620000, '',
            -810000, -405000, -270000, -135000, '',
            810000, -180000, 630000, '',
            -90000, 45000, -135000, '',
            540000, -108000, -54000, '',
            378000
        ]
    }
    
    # Função para aplicar formatação
    def aplicar_formatacao(ws, titulo):
        # Estilo do cabeçalho
        header_font = Font(bold=True, color="FFFFFF", size=12)
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        
        # Estilo dos totais
        total_font = Font(bold=True, size=11)
        total_fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
        
        # Bordas
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'), 
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Aplicar formatação ao cabeçalho
        for col in range(1, 4):
            cell = ws.cell(row=1, column=col)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.border = thin_border
        
        # Aplicar formatação ao conteúdo
        for row in range(2, ws.max_row + 1):
            for col in range(1, 4):
                cell = ws.cell(row=row, column=col)
                cell.border = thin_border
                
                # Formatar valores numéricos
                if col > 1 and cell.value and str(cell.value).replace('-', '').replace('.', '').isdigit():
                    cell.number_format = '#,##0'
                    cell.alignment = Alignment(horizontal='right')
                
                # Destacar totais (contas em maiúsculo)
                if col == 1 and cell.value and isinstance(cell.value, str):
                    if cell.value.isupper() and cell.value.strip():
                        cell.font = total_font
                        for c in range(1, 4):
                            ws.cell(row=row, column=c).fill = total_fill
        
        # Ajustar largura das colunas
        ws.column_dimensions['A'].width = 35
        ws.column_dimensions['B'].width = 15
        ws.column_dimensions['C'].width = 15
        
        # Adicionar título
        ws.insert_rows(1)
        ws.merge_cells('A1:C1')
        title_cell = ws.cell(row=1, column=1, value=titulo)
        title_cell.font = Font(bold=True, size=14, color="366092")
        title_cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Adicionar instruções
        ws.insert_rows(1)
        ws.merge_cells('A1:C1')
        instruction_cell = ws.cell(row=1, column=1, 
                                 value="INSTRUÇÕES: Preencha os valores nas colunas B e C. Use valores negativos para despesas/custos na DRE.")
        instruction_cell.font = Font(italic=True, size=10, color="666666")
        instruction_cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Criar arquivo Excel para Balanço
    df_balanco = pd.DataFrame(dados_balanco)
    
    with pd.ExcelWriter('data/modelo_balanco_patrimonial.xlsx', engine='openpyxl') as writer:
        df_balanco.to_excel(writer, sheet_name='Balanço Patrimonial', index=False)
        ws = writer.sheets['Balanço Patrimonial']
        aplicar_formatacao(ws, "MODELO - BALANÇO PATRIMONIAL")
    
    # Criar arquivo Excel para DRE  
    df_dre = pd.DataFrame(dados_dre)
    
    with pd.ExcelWriter('data/modelo_dre.xlsx', engine='openpyxl') as writer:
        df_dre.to_excel(writer, sheet_name='DRE', index=False)
        ws = writer.sheets['DRE']
        aplicar_formatacao(ws, "MODELO - DEMONSTRAÇÃO DO RESULTADO DO EXERCÍCIO")
    
    # Criar arquivo combinado
    with pd.ExcelWriter('data/modelo_completo_analise_financeira.xlsx', engine='openpyxl') as writer:
        # Aba do Balanço
        df_balanco.to_excel(writer, sheet_name='Balanço Patrimonial', index=False)
        ws_balanco = writer.sheets['Balanço Patrimonial']
        aplicar_formatacao(ws_balanco, "BALANÇO PATRIMONIAL")
        
        # Aba da DRE
        df_dre.to_excel(writer, sheet_name='DRE', index=False)
        ws_dre = writer.sheets['DRE']
        aplicar_formatacao(ws_dre, "DEMONSTRAÇÃO DO RESULTADO DO EXERCÍCIO")
        
        # Aba de instruções
        instrucoes = pd.DataFrame({
            'INSTRUÇÕES DE USO': [
                '1. BALANÇO PATRIMONIAL:',
                '   - Preencha os valores do Ativo, Passivo e Patrimônio Líquido',
                '   - Valor_Atual: período mais recente',
                '   - Valor_Anterior: período anterior para comparação',
                '',
                '2. DRE - DEMONSTRAÇÃO DO RESULTADO:',
                '   - Preencha receitas com valores positivos',
                '   - Preencha custos e despesas com valores NEGATIVOS',
                '   - Ex: Custo dos Produtos Vendidos = -2.700.000',
                '',
                '3. FORMATAÇÃO:',
                '   - Use apenas números (sem pontos ou vírgulas)',
                '   - Ex: 1500000 para R$ 1.500.000',
                '   - Valores negativos: -2700000 para R$ -2.700.000',
                '',
                '4. UPLOAD NO SISTEMA:',
                '   - Salve o arquivo após preencher',
                '   - Faça upload na aba "Dados" do sistema',
                '   - Selecione a aba correspondente (Balanço ou DRE)',
                '',
                '5. CONTAS OBRIGATÓRIAS:',
                '   - ATIVO TOTAL',
                '   - PASSIVO CIRCULANTE',
                '   - PATRIMÔNIO LÍQUIDO',
                '   - RECEITA LÍQUIDA',
                '   - LUCRO LÍQUIDO',
                '',
                'DICAS:',
                '- Mantenha a estrutura das contas',
                '- Não altere os nomes das contas principais',
                '- Pode adicionar sub-contas se necessário',
                '- Deixe linhas em branco para separação visual'
            ]
        })
        
        instrucoes.to_excel(writer, sheet_name='INSTRUÇÕES', index=False)
        ws_instrucoes = writer.sheets['INSTRUÇÕES']
        
        # Formatação das instruções
        for row in range(1, len(instrucoes) + 2):
            cell = ws_instrucoes.cell(row=row, column=1)
            if row == 1:
                cell.font = Font(bold=True, size=14, color="366092")
            else:
                if cell.value and str(cell.value).endswith(':'):
                    cell.font = Font(bold=True, size=11, color="366092")
                elif cell.value and str(cell.value).startswith('   '):
                    cell.font = Font(size=10, color="444444")
                elif cell.value and str(cell.value).startswith('DICAS'):
                    cell.font = Font(bold=True, size=12, color="D35400")
                else:
                    cell.font = Font(size=10)
            
            cell.alignment = Alignment(horizontal='left', vertical='top', wrap_text=True)
        
        ws_instrucoes.column_dimensions['A'].width = 80
    
    print("✅ Modelos Excel criados com sucesso!")
    print("📁 Arquivos gerados:")
    print("   - modelo_balanco_patrimonial.xlsx")
    print("   - modelo_dre.xlsx") 
    print("   - modelo_completo_analise_financeira.xlsx")
    print("   - modelo_balanco_patrimonial.csv")
    print("   - modelo_dre.csv")

if __name__ == "__main__":
    # Verificar se a pasta data existe
    if not os.path.exists('data'):
        os.makedirs('data')
    
    criar_modelos_excel()
