class InstructorFicha:
    def __init__(self, idInstructorFicha, rol):
        self.idInstructorFicha = idInstructorFicha
        self.rol = rol

        self.asignaciones = []

    def getIdIntructorFicha(self):
        return self.idInstructorFicha
    
    def getRol(self):
        return self.rol
    
    def agregarAsignacion(self, asignacion):
        self.asignaciones.append(asignacion)

    #clase instructor ficha
    #Representa el rol de el instructor de ficha