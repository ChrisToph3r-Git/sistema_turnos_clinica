
from modelos.turno import Turno


# Clase encargada de administrar los turnos de la clínica.
class Clinica:

    def __init__(self):

        # Vector de registros de turnos médicos.
        self.__turnos = []

        # Vectores de días y horarios.
        self.__dias = Turno.DIAS.copy()
        self.__horarios = Turno.HORARIOS.copy()

        # Matriz bidimensional de disponibilidad.
        # 0 = Disponible, 1 = Ocupado.
        self.__matriz = [
            [0 for hora in self.__horarios]
            for dia in self.__dias
        ]

    # Registrar un nuevo turno.
    def registrar_turno(self, turno):

        if not isinstance(turno, Turno):
            raise ValueError("El registro del turno no es válido.")

        fila = self.__dias.index(turno.dia)
        columna = self.__horarios.index(turno.hora)

        # Comprobar la disponibilidad.
        if self.__matriz[fila][columna] == 1:
            raise ValueError("El horario seleccionado está ocupado.")

        # Comprobar el código de atención.
        codigo_esperado = "P" if turno.paciente.prioritario else "N"

        if turno.codigo != codigo_esperado:
            raise ValueError("El código de atención no coincide.")

        # Agregar el registro al vector.
        self.__turnos.append(turno)

        # Actualizar la matriz de disponibilidad.
        self.__matriz[fila][columna] = 1

        return "Turno registrado correctamente."

    # Visualizar todos los turnos registrados.
    def listar_turnos(self):
        return self.__turnos.copy()

    # Consultar turnos por cédula o nombre.
    def consultar_turnos(self, criterio):

        criterio = str(criterio).strip().lower()

        if not criterio:
            raise ValueError("Ingrese un criterio de búsqueda.")

        resultados = []

        for turno in self.__turnos:

            if (criterio == turno.paciente.cedula
                    or criterio in turno.paciente.nombres.lower()):

                resultados.append(turno)

        return resultados

    # Obtener una copia de la matriz.
    def obtener_matriz(self):
        return [fila.copy() for fila in self.__matriz]

    # Obtener los días disponibles.
    def obtener_dias(self):
        return self.__dias.copy()

    # Obtener los horarios disponibles.
    def obtener_horarios(self):
        return self.__horarios.copy()

    # Generar el reporte de resumen.
    def generar_reporte(self):

        total = len(self.__dias) * len(self.__horarios)

        ocupados = 0
        prioritarios = 0
        ingresos = 0.0

        # Recorrer la matriz.
        for fila in self.__matriz:
            for estado in fila:
                ocupados += estado

        disponibles = total - ocupados

        # Recorrer el vector de registros.
        for turno in self.__turnos:

            ingresos += turno.valor_consulta

            if turno.paciente.prioritario:
                prioritarios += 1

        normales = len(self.__turnos) - prioritarios

        promedio = (
            ingresos / len(self.__turnos)
            if self.__turnos else 0.0
        )

        return (
            f"REPORTE GENERAL DE TURNOS\n"
            f"------------------------------\n"
            f"Capacidad total: {total}\n"
            f"Turnos registrados: {ocupados}\n"
            f"Turnos disponibles: {disponibles}\n"
            f"Atenciones prioritarias: {prioritarios}\n"
            f"Atenciones normales: {normales}\n"
            f"Valor total de consultas: ${ingresos:.2f}\n"
            f"Promedio por consulta: ${promedio:.2f}"
        )
