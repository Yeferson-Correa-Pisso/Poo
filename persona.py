class Persona:
    def __init__(self, idPersona, nombre, documento, correo, telefono, fechaRegistro):
        self.idPersona = idPersona
        self.nombre = nombre
        self.documento = documento
        self.correo = correo
        self.telefono = telefono
        self.fechaRegistro = fechaRegistro


    def getId(self):
        return self.idPersona
    
    def getNombre(self):
        return self.documento
    
    def getDocumento(self):
        return self.correo
    
    def getCorreo(self):
        return self.correo
    
    def getTelefono(self):
        return self.telefono
