from datetime import datetime

class IncidenciaDto:
    def __init__(self, descripcion, estado="Abierta"):
        self._descripcion = descripcion
        self._fecha_reporte = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._estado = estado

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def fecha_reporte(self):
        return self._fecha_reporte

    @property
    def estado(self):
        return self._estado