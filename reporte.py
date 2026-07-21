class Reporte:
    def __init__(self, idReporte, tipo, fechaGeneracion, descripcion):
        self.idReporte = idReporte
        self.tipo = tipo
        self.fechaGeneracion = fechaGeneracion
        self.descripcion = descripcion

    def generar(self):
        print("Generando reporte '" + self.tipo + "' con id " + str(self.idReporte))

    def getIdReporte(self):
        return self.idReporte
    
    def getTipo(self):
        return self.tipo
    
    def getFechaGeneracion(self):
        return self.fechaGeneracion 

