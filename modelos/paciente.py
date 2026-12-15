
# Clase que representa los datos personales de un paciente.

class Paciente:

    def __init__(self, cedula, nombres, edad, prioritario):
        self.cedula = cedula
        self.nombres = nombres
        self.edad = edad
        self.prioritario = prioritario

    # Encapsulamiento y validación de la cédula.
    @property
    def cedula(self):
        return self.__cedula

    @cedula.setter
    def cedula(self, valor):
        valor = str(valor).strip()

        if len(valor) != 10 or not valor.isascii() or not valor.isdigit():
            raise ValueError("La cédula debe contener 10 dígitos.")

        self.__cedula = valor

    # Encapsulamiento y validación de los nombres.
    @property
    def nombres(self):
        return self.__nombres

    @nombres.setter
    def nombres(self, valor):
        valor = str(valor).strip()

        if not valor or not valor.replace(" ", "").isalpha():
            raise ValueError("Ingrese nombres válidos.")

        self.__nombres = valor

    # Encapsulamiento y validación de la edad.
    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        try:
            valor = int(str(valor).strip())
        except ValueError:
            raise ValueError("La edad debe ser un número entero.")

        if not 0 <= valor <= 120:
            raise ValueError("La edad debe estar entre 0 y 120 años.")

        self.__edad = valor

    # Encapsulamiento de la atención prioritaria.
    @property
    def prioritario(self):
        return self.__prioritario

    @prioritario.setter
    def prioritario(self, valor):
        if not isinstance(valor, bool):
            raise ValueError("La atención prioritaria debe ser lógica.")

        self.__prioritario = valor

    # Método para mostrar la información del paciente.
    def mostrar_informacion(self):
        prioridad = "Sí" if self.prioritario else "No"

        return (
            f"Cédula: {self.cedula}\n"
            f"Nombres: {self.nombres}\n"
            f"Edad: {self.edad}\n"
            f"Atención prioritaria: {prioridad}"
        )
