class AsignacionActividad: 
    def __init__(self, idAsignacion, fechaAsignacion, fechaLimiteEntrega, estado,
               actividad, aprendiz, instructorFicha=None):
        self.idAsignacion = idAsignacion
        self.fechaAsignacion = fechaAsignacion
        self.fechaLimiteEntrega = fechaLimiteEntrega
        self.estado = estado
        self.actividad = actividad
        self.aprendiz = aprendiz
        self.instructorFicha = instructorFicha

        self.entrega = None

    def getIdAsignacion(self):
        return self.idAsignacion
    
    def getFechaAsignacion(self):
        return self.fechaAsignacion
    
    def getFechaLimiteentrega(self):
        return self.fechaLimiteEntrega
    
    def getEstado(self):
        return self.estado
    
    def registrarEntrega(self, entrega):
        self.entrega = entrega