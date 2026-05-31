from datetime import datetime

class ContratoDto:
    def __init__(self, inquilino, fecha_inicio, fianza):
        self._inquilino = inquilino
        self._fecha_inicio = fecha_inicio 
        self._fianza = fianza

    @property
    def inquilino(self):
        return self._inquilino

    @property
    def fecha_inicio(self):
        return self._fecha_inicio

    @property
    def fianza(self):
        return self._fianza

    def __str__(self):
        return f"Contrato de {self.inquilino} (Inicio: {self.fecha_inicio})"