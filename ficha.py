class Ficha:
    def __init__(self, idFicha, codigo, numero, fechaInicio, fechaFin, estado):
        self.idFicha = idFicha
        self.codigo = codigo
        self.numero = numero
        self.fechaIncio = fechaInicio
        self.fechaFin = fechaFin
        self.estado = estado

        self.instructorFicha = None #Instructor a cargo de la ficha

    def getIdFicha(self):
        return self.idFicha
    
    def getCodigo(self):
        return self.codigo
    
    def getNumero(self):
        return self.numero
    
    def asignarInstructorFicha(self, instructorFicha):
        self.instructorFicha = instructorFicha

#Clase ficha