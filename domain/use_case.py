from .registro import Registro
# Importando a classe do arquivo 'registro' para salvar os dados do registro criado

from ports.rep_regis import RepositorioDeRegistros
# Importa a classe da pasta 'ports'. O arquivo dentro da pasta serve para a chamada da função salvar, ela será chamada apenas quando o registro for validado, assim a função efetuará a gravação do registro

class CriarRegistroUseCase:
    def __init__ (self, repositorio: RepositorioDeRegistros):
        self.repositorio = repositorio
        
    def executar(self, dados: dict) -> Registro:
        
        
        nota_formatada = 'ok' if dados["nf"] == 'Sim' else 'SEM NOTA'

        registro = Registro(
            tip_Doc=dados["tip_Doc"],
            num_Doc=dados["num_Doc"],
            form_Pagto=dados["form_Pagto"],
            fornecedor=dados["fornecedor"],
            grupo=dados["grupo"],
            cliente=dados["cliente"],
            site_id=dados["site_id"],
            municipio=dados["municipio"],
            uf=dados["uf"],
            regional=dados["regional"],
            descricao=dados["descricao"],
            nf=nota_formatada,
            valor=dados["valor"]
        )

        registro.validar_dados()
        self.repositorio.salvar(registro)        

        return registro
