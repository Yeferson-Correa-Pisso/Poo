class Calificacion:
    def __init__(self, idCalificacion, puntuacion, observaciones, fechaCalificacion):
        self.idCalificacion = idCalificacion
        self.puntuacion = puntuacion
        self.observaciones = observaciones
        self.fechaCalificacion = fechaCalificacion

    def getIdCalificacion(self):
        return self.idCalificacion
    
    def getPuntuacion(self):
        return self.puntuacion
    
    def getFechaCalificacion(self):
        return self.fechaCalificacion
    
# Clase Calificacion