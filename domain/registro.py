from dataclasses import dataclass 
# Importa a função 'dataclass' da biblioteca, serve para facilitar e simplificar a criação de classes. Usando ela apenas definimos o nome da classe e seu tipo de dado. O Python automaticamente gera os metodos basicos

import time
# Importando a biblioteca 'time' para se obter a data atual mediante ao relogio do sistema

from .exceptions import RegistroInvalido
# Importando uma classe de um arquivo criado. Exclusivamente para tratar erros

@dataclass
class Registro:
    tip_Doc: str
    num_Doc: str
    form_Pagto: str
    fornecedor: str
    grupo: str
    cliente: str
    site_id: str
    municipio: str
    uf: str
    regional: str
    descricao: str
    nf: str
    valor: float
    data: str = time.strftime("%d/%m/%Y")
    

    def validar_dados(self):
        if self.valor <= 0:
            raise RegistroInvalido("O valor deve ser maior que zero.")
        
        if self.nf not in ["ok", "SEM NOTA"]:
            raise RegistroInvalido("A nota fiscal é inválida")    
    
