from persona import Persona

class Aprendiz(Persona):
    def __init__(self, idPersona, nombre, documento, correo, telefono, fechaRegistro,
               idAprendiz, ficha, programaFormacion, estado):
        #Constructor = persona para llenar los datos comunes
        super().__init__(idPersona, nombre, documento, correo, telefono, fechaRegistro)

        self.idAprendiz =idAprendiz
        self.ficha = ficha
        self.programacion = programaFormacion
        self.estado = estado

        self.asignaciones = []

    def getIdAprendiz(self):
        return self.idAprendiz
    
    def getFicha(self):
        return self.ficha
    
    def getProgramaFormacion(self):
        return self.getProgramaFormacion
    
    def getEstado(self):
        return self.estado
    
    def agregarAsignacion(self, asignacion):
        self.asignaciones.append(asignacion)