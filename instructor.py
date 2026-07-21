from persona import Persona

class Instructor(Persona):
    def __init__(self, idPersona, nombre, documento, correo, telefono, fechaRegistro,
               idInstructor, especialidad, estado):
        super().__init__(idPersona, nombre, documento, correo, telefono, fechaRegistro)

        self.idInstructor = idInstructor
        self.especialidad = especialidad
        self.estado = estado


    def getIdInstructor(self):
        return self.idInstructor
    
    def getEspecialidad(self):
        return self.especialidad
    
    def getEstado(self):
        return self.estado
    
#clase instructor
#hereda de persona (herencia)