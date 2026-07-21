# Clase ProgramaFormacion
# Un programa de formacion puede tener varias fichas (relacion 1 a muchos).

class ProgramaFormacion:
    def __init__(self, idPrograma, nombre, descripcion):
        self.idPrograma = idPrograma
        self.nombre = nombre
        self.descripcion = descripcion

        # Aqui guardamos las fichas que pertenecen a este programa
        self.fichas = []

    def getIdPrograma(self):
        return self.idPrograma

    def getNombre(self):
        return self.nombre

    def getDescripcion(self):
        return self.descripcion

    def agregarFicha(self, ficha):
        self.fichas.append(ficha)
