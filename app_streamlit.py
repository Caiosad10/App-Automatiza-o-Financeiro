import streamlit as st
from adapters.excel_adapter import ExcelAdapter
from adapters.sqlite_adapter import SQLiteAdapter
from domain.use_case import CriarRegistroUseCase

st.title("📋 PROGRAMAÇÃO DIARIA FINANCEIRA")

dados= {}

if "reset_form" not in st.session_state:
    st.session_state.reset_form = False

if st.session_state.reset_form:
        st.session_state["tipDocument"] = "RECIBO"
        st.session_state["numDocument"] = ""
        st.session_state["formPagto"] = "BOLETO"
        st.session_state["fornecedor"] = ""
        st.session_state["grupo"] = "ADMINSITRATIVO"
        st.session_state["cliente"] = ""
        st.session_state["site_id"] = ""
        st.session_state["municipio"] = ""
        st.session_state["uf"] = ""
        st.session_state["regional"] = ""
        st.session_state["descricao"] = ""
        st.session_state["nf"] = "SIM"
        st.session_state["valor"] = 0.0

        st.session_state.reset_form = False

dados["tip_Doc"] = st.selectbox("Tipo de documento: (RECIBO, BOLETO, NF, PC, GUIA DE RECOLHIMENTO)\n", ["RECIBO", "BOLETO", "NF", "PC", "GUIA DE RECOLHIMENTO"], key="tipDocument")
dados["num_Doc"] = st.text_input("Número do documento: (Nº do PC, Mês/Ano do Boleto, Nº do Doc)\n", key="numDocument")
dados["form_Pagto"] = st.selectbox("Forma de pagamento: (BOLETO, PIX)\n", ["BOLETO", "PIX"], key="formPagto")
dados["fornecedor"] = st.text_input("Fornecedor: (Nome/Razão Social)\n", key="fornecedor")
dados["grupo"] = st.selectbox("Grupo: (ADMINSITRATIVO, OBRA)\n", ["ADMINSITRATIVO", "OBRA"], key="grupo")
dados["cliente"] = st.selectbox("Cliente: (CITRA, TIM, METIS REUSO, REUSO, REUSO MW, REMANEJAMENTO, TIM ROLLOUT, PROJETO AEV)\n", ["CITRA", "TIM", "METIS REUSO", "REUSO", "REUSO MW", "REMANEJAMENTO", "TIM ROLLOUT", "PROJETO AEV"], key="cliente")
dados["site_id"] = st.text_input("SITE ID: \n", key="site_id")
dados["municipio"] = st.text_input("Município: \n", key="municipio")
dados["uf"] = st.text_input("UF: \n", key="uf")
dados["regional"] = st.text_input("Regional: (TRJ, TNO, TNE, TSP, TLE, TCO..)\n", key="regional")
dados["descricao"] = st.text_area("Descrição: \n", key="descricao")
dados["nf"] = st.radio("Há nota fiscal?\n", ["Sim", "Não"], key="nf") 
dados["valor"] = st.number_input("Valor:\n", min_value=0.0, format="%.2f", key="valor")

st.write("---")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button ("💾 Salvar no Excel"):
        try:
            repositorio_excel = ExcelAdapter()
            use_case_excel = CriarRegistroUseCase(repositorio_excel)
            use_case_excel.executar(dados)
            st.success("Registro salvo com sucesso no Excel!")
        except Exception as e:
            st.error(f"Erro ao salvar no Excel: {e}")
    
with col2:
    if st.button ("💾 Salvar no SQLite"):
        try:
            repositorio_sqlite = SQLiteAdapter("registros.db")
            use_case_sqlite = CriarRegistroUseCase(repositorio_sqlite)
            use_case_sqlite.executar(dados)
            st.success("Registro salvo com sucesso no SQLite!")
        except Exception as e:
            st.error(f"Erro ao salvar no SQLite: {e}")

with col3:
    if st.button ("🔄 Limpar Formulário"):
        st.session_state.reset_form = True
        st.rerun()