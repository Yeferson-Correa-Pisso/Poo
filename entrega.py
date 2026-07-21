class Entrega:
    def __init__(self, idEntrega, fechaEntrega, archivo, observaciones, estado):
        self.idEntrega = idEntrega
        self.fechaEntega = fechaEntrega
        self.archivo = archivo
        self.observaciones = observaciones
        self.estado = estado
        
        self.calificacion = None #Puede tener o no una calificacion

    def getIdEntrega(self):
        return self.idEntrega
    
    def getFechaEntrega(self):
        return self.fechaEntrega
    
    def getEstado(self):
        return self.estado
    
    def registrarCalificacion(self, calificacion):
        self.calificacion = calificacion

#Clase entrega
