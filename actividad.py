#   Clase -> actividad

from reporte import Reporte

class Actividad:
    def __init__(self, idActividad, titulo, descripcion, fechaCreacion, fechaLimite,
               tipo, puntajeMaximo, estado):
        self.idActividad = idActividad
        self.titulo = titulo
        self.descripcion = descripcion
        self.fechaCreacion = fechaCreacion
        self.fechaLimite = fechaLimite
        self.tipo = tipo
        self.puntajeMaximo = puntajeMaximo
        self.estado = estado

        self.asignaciones = []

    def getIdActividad(self):
        return self.ideActividad
    
    def getTitulo(self):
        return self.titulo
    
    def getFechaLimite(self):
        return self.fechaLimite
    
    def getPuntajeMaximo(self):
        return self.puntajeMaximo
    
    def getEstado(self):
        return self.estado
    
    def agregarAsignacion(self, asignacion):
        self.asignaciones.append(asignacion)

    def generarReporte(self, idReporte, tipo, FechaGeneracion, descripcion):
        reporte = Reporte(idReporte, tipo, FechaGeneracion, descripcion)
        reporte.generar()
        return reporte

        