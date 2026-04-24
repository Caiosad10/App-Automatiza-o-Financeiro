from abc import ABC, abstractmethod

class RepositorioDeRegistros(ABC):
    @abstractmethod
    def salvar(self, registro):
        pass