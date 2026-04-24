import sqlite3
from ports.rep_regis import RepositorioDeRegistros

class SQLiteAdapter(RepositorioDeRegistros):
    def __init__(self, caminho_banco):
        self.caminho_banco = caminho_banco
        self.criar_tabela()
    

    def criar_tabela(self):
        try:
            conexao = sqlite3.connect(self.caminho_banco)
            cursor = conexao.cursor()

            cursor.execute('''
                CREATE TABLE IF NOT EXISTS registros (
                    tip_Doc TEXT,
                    num_Doc TEXT,
                    form_Pagto TEXT,
                    fornecedor TEXT,
                    grupo TEXT,
                    cliente TEXT,
                    site_id TEXT,
                    municipio TEXT,
                    uf TEXT,
                    regional TEXT,
                    descricao TEXT,
                    nf TEXT,
                    data DATE,
                    valor REAL
                )
            ''')

            conexao.commit()
            conexao.close()

        except Exception as e:
            raise Exception(f"Erro ao criar a tabela no banco de dados: {e}")
        
    def salvar(self, registro):
        try:
            conexao = sqlite3.connect(self.caminho_banco)
            cursor = conexao.cursor()

            valores = [
                registro.tip_Doc,
                registro.num_Doc,
                registro.form_Pagto,
                registro.fornecedor,
                registro.grupo,
                registro.cliente,
                registro.site_id,
                registro.municipio,
                registro.uf,
                registro.regional,
                registro.descricao,
                registro.nf,
                registro.data,
                registro.valor
            ]

            cursor.execute('''
                INSERT INTO registros VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',  valores)

            conexao.commit()
            conexao.close()

        except Exception as e:
            raise Exception(f"Erro ao salvar os dados no banco de dados SQLite: {e}") from e
