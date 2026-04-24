from ports.rep_regis import RepositorioDeRegistros 
# 
from openpyxl import load_workbook

class ExcelAdapter(RepositorioDeRegistros):
    def __init__(self):
        self.caminho_arquivo = 'dados_16-04-2026.xlsx'

    def salvar(self, registro):
        try:

            linha_atual = 3
            arquivo = load_workbook(self.caminho_arquivo)
            planilha = arquivo.active

            while planilha.cell(row=linha_atual, column=1).value is not None:
                linha_atual += 1
            
            planilha.cell(row=linha_atual, column=1).value = registro.tip_Doc
            planilha.cell(row=linha_atual, column=2).value = registro.num_Doc
            planilha.cell(row=linha_atual, column=3).value = registro.form_Pagto
            planilha.cell(row=linha_atual, column=4).value = registro.fornecedor
            planilha.cell(row=linha_atual, column=5).value = registro.grupo
            planilha.cell(row=linha_atual, column=6).value = registro.cliente
            planilha.cell(row=linha_atual, column=7).value = registro.site_id
            planilha.cell(row=linha_atual, column=8).value = registro.municipio
            planilha.cell(row=linha_atual, column=9).value = registro.uf
            planilha.cell(row=linha_atual, column=10).value = registro.regional
            planilha.cell(row=linha_atual, column=11).value = registro.descricao
            planilha.cell(row=linha_atual, column=12).value = registro.nf
            planilha.cell(row=linha_atual, column=13).value = registro.data
            planilha.cell(row=linha_atual, column=14).value = registro.valor

            

#            while True:
#               if planilha.cell(row=linha_atual, column=1).value is None:
#                    break
#                else:
#                    linha_atual += 1

            arquivo.save(self.caminho_arquivo)
        except Exception as e:
            raise Exception(f"Erro ao salvar os dados no arquivo Excel: {e}") from e




