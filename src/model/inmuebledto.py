class InmuebleDto:
    def __init__(self, direccion, tipo, precio_mensual, descripcion=""):
        self._direccion = direccion
        self._tipo = tipo
        self._precio_mensual = precio_mensual
        self._descripcion = descripcion
        self._contratos_oids = []

    @property
    def direccion(self):
        return self._direccion

    @property
    def tipo(self):
        return self._tipo

    @property
    def precio_mensual(self):
        return self._precio_mensual
    
    @property
    def descripcion(self):
        if not self.__dict__.get("_descripcion"):
            self._descripcion = "Excelente inmueble listo para entrar a vivir. Instalaciones cuidadas y alta eficiencia."
        return self._descripcion
    
    @property
    def contratos_oids(self):
        if not self.__dict__.get("_contratos_oids"):
            self._contratos_oids = []
        return self._contratos_oids

    def add_contrato_oid(self, contrato_oid):
        self.contratos_oids.append(contrato_oid)
        
    @property
    def incidencias_oids(self):
        if not self.__dict__.get("_incidencias_oids"):
            self._incidencias_oids = []
        return self._incidencias_oids

    def add_incidencia_oid(self, incidencia_oid):
        self.incidencias_oids.append(incidencia_oid)

    def __str__(self):
        return f"{self.tipo} en {self.direccion} ({self.precio_mensual}€)"