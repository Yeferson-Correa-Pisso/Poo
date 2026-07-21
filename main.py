# main.py
# Aqui juntamos todas las clases y probamos que funcionan juntas.

from datetime import date

from persona import Persona
from aprendiz import Aprendiz
from instructor import Instructor
from programa_formacion import ProgramaFormacion
from ficha import Ficha
from instructor_ficha import InstructorFicha
from actividad import Actividad
from asignacion_actividad import AsignacionActividad
from entrega import Entrega
from calificacion import Calificacion


def main():
    # 1. Creamos el programa de formacion y su ficha
    programa = ProgramaFormacion(1, "Analisis y Desarrollo de Software", "ADSO")
    ficha = Ficha(1, "3410385", "001", date(2026, 7, 21), date(2027, 7, 14), "Activa")
    programa.agregarFicha(ficha)

    # 2. Creamos un instructor y lo relacionamos con la ficha
    instructor = Instructor(1, "-------", "Janier Ballesteros", "----------",
                             "3001234567", date(2026, 1, 1), 1, "Software", "Activo")
    instructorFicha = InstructorFicha(1, "Instructor Lider")
    ficha.asignarInstructorFicha(instructorFicha)

    # 3. Creamos un aprendiz
    aprendiz = Aprendiz(2, "1144625571", "Yeferson Correa Pisso", "ycp34978809@soy.sena.edu.co",
                         "3007654321", date(2026, 1, 15), 1, "3410385",
                         "Analisis y Desarrollo de Software", "En formacion")

    # 4. Creamos una actividad y la asignamos al aprendiz
    actividad = Actividad(1, "Taller Poo", "Entender los el diagrama de clases y enterpretarlo en codigo PYTHON",
                           date(2026, 7, 14), date(2026, 7, 21), "Producto", 100.0, "Abierta")

    asignacion = AsignacionActividad(1, date(2026, 7, 14), date(2026, 7, 21),
                                      "Pendiente", actividad, aprendiz, instructorFicha)
    actividad.agregarAsignacion(asignacion)
    aprendiz.agregarAsignacion(asignacion)
    instructorFicha.agregarAsignacion(asignacion)

    # 5. El aprendiz hace la entrega
    entrega = Entrega(1, date(2026, 7, 21), "taller_uml.zip", "Entrega a tiempo", "Entregada")
    asignacion.registrarEntrega(entrega)

    # 6. El instructor califica la entrega
    calificacion = Calificacion(1, 95.0, "Excelente trabajo", date(2026, 7, 21))
    entrega.registrarCalificacion(calificacion)

    # 7. La actividad genera un reporte
    reporte = actividad.generarReporte(1, "Cumplimiento", date(2026, 7, 21),
                                        "Reporte de entregas de la actividad Taller UML")

    # Mostramos los resultados en pantalla
    print("\n--- Resultado ---")
    print("Programa:", programa.getNombre())
    print("Ficha:", ficha.getCodigo())
    print("Instructor a cargo:", instructor.getNombre(), "-", instructorFicha.getRol())
    print("Aprendiz:", aprendiz.getNombre())
    print("Actividad:", actividad.getTitulo())
    print("Estado de la asignacion:", asignacion.getEstado())
    print("Archivo entregado:", entrega.getIdEntrega(), "-", entrega.getEstado())
    print("Puntuacion obtenida:", calificacion.getPuntuacion())
    print("Reporte generado:", reporte.getTipo())


if __name__ == "__main__":
    main()
