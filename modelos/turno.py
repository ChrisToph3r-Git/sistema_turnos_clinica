
from modelos.paciente import Paciente
import math


# Clase que representa un registro de turno médico.
class Turno:

    DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    HORARIOS = ["08:00", "09:00", "10:00", "11:00", "12:00"]

    ESPECIALIDADES = [
        "Medicina general",
        "Odontología",
        "Pediatría",
        "Cardiología",
        "Dermatología"
    ]

    def __init__(self, paciente, especialidad, dia, hora,
                 valor_consulta, codigo):

        self.paciente = paciente
        self.especialidad = especialidad
        self.dia = dia
        self.hora = hora
        self.valor_consulta = valor_consulta
        self.codigo = codigo

    # Validación del objeto paciente.
    @property
    def paciente(self):
        return self.__paciente

    @paciente.setter
    def paciente(self, valor):
        if not isinstance(valor, Paciente):
            raise ValueError("Debe ingresar un paciente válido.")

        self.__paciente = valor

    # Validación de la especialidad médica.
    @property
    def especialidad(self):
        return self.__especialidad

    @especialidad.setter
    def especialidad(self, valor):
        if valor not in self.ESPECIALIDADES:
            raise ValueError("Seleccione una especialidad válida.")

        self.__especialidad = valor

    # Validación del día.
    @property
    def dia(self):
        return self.__dia

    @dia.setter
    def dia(self, valor):
        if valor not in self.DIAS:
            raise ValueError("Seleccione un día válido.")

        self.__dia = valor

    # Validación de la hora.
    @property
    def hora(self):
        return self.__hora

    @hora.setter
    def hora(self, valor):
        if valor not in self.HORARIOS:
            raise ValueError("Seleccione un horario válido.")

        self.__hora = valor

    # Conversión y validación del valor de la consulta.
    @property
    def valor_consulta(self):
        return self.__valor_consulta

    @valor_consulta.setter
    def valor_consulta(self, valor):
        try:
            valor = float(valor)
        except (ValueError, TypeError):
            raise ValueError("Ingrese un valor numérico válido.")

        if not math.isfinite(valor) or valor <= 0:
            raise ValueError("El valor de la consulta debe ser positivo.")

        self.__valor_consulta = valor

    # Equivalente al tipo de dato carácter.
    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, valor):
        valor = str(valor).strip().upper()

        if valor not in ("N", "P"):
            raise ValueError("El código debe ser N o P.")

        self.__codigo = valor

    # Método para mostrar el registro completo.
    def mostrar_informacion(self):
        return (
            f"{self.paciente.mostrar_informacion()}\n"
            f"Especialidad: {self.especialidad}\n"
            f"Día: {self.dia}\n"
            f"Hora: {self.hora}\n"
            f"Valor de consulta: ${self.valor_consulta:.2f}\n"
            f"Código: {self.codigo}"
        )
