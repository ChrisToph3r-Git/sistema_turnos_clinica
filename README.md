## Información académica

- **Universidad:** Universidad Estatal Amazónica (UEA).
- **Carrera:** Ingeniería en Tecnologías de la Información.
- **Asignatura:** Estructura de Datos.
- **Unidad I:** Tipos de datos.
- **Práctica N.º 01:** Identificación y aplicación de tipos de datos en la resolución de problemas.
- **Periodo académico:** Octubre 2026 - abril 2027.
- **Modalidad de trabajo:** Grupal.

### Integrantes

- Constante Gallo Damiana Soledad
- Chicaiza Paucar Katrin Iveth
- Paredes Jimenéz Christopher Leonardo

## Descripción del proyecto

El Sistema de Turnos Médicos es una aplicación de escritorio desarrollada en Python mediante la biblioteca Tkinter. Su finalidad es facilitar el registro, visualización y consulta de turnos médicos, permitiendo organizar la información de los pacientes y controlar la disponibilidad de horarios.

El proyecto aplica los conocimientos de tipos de datos, estructuras de datos y Programación Orientada a Objetos adquiridos durante la Unidad I.

## Objetivo

Desarrollar una aplicación que permita gestionar los turnos de una clínica mediante vectores, matrices, clases y tipos de datos primitivos, incorporando validaciones y control de excepciones.

## Funcionalidades

- Registro de pacientes y turnos médicos.
- Visualización de los turnos registrados.
- Consulta de pacientes por nombre o cédula.
- Matriz de disponibilidad de días y horarios.
- Reporte general de turnos.
- Identificación de pacientes con atención prioritaria.
- Cálculo del valor total y promedio de las consultas.
- Validación de cédulas, edades y valores de consulta.
- Prevención de registros en horarios ocupados.
- Limpieza del formulario.
- Cierre de la aplicación.

## Tipos de datos utilizados

| Tipo de dato | Python | Aplicación |
|---|---|---|
| Entero | int | Edad del paciente y cantidad de turnos. |
| Real | float | Valor de las consultas y promedios. |
| Texto | str | Cédula, nombres, especialidad, día y hora. |
| Carácter | str de longitud 1 | Código de atención P o N. |
| Lógico | bool | Atención prioritaria. |

Python no posee un tipo de dato carácter independiente, por lo que se representa mediante una cadena de longitud uno.

## Estructuras de datos utilizadas

- **Vectores:** permiten almacenar los turnos registrados, días y horarios disponibles.
- **Matrices:** representan la disponibilidad de turnos mediante cinco filas y cinco columnas.
- **Registros:** los objetos agrupan los datos relacionados con cada paciente y turno.
- **Clases:** permiten organizar los atributos y métodos mediante Programación Orientada a Objetos.

La matriz utiliza el valor 0 para representar un horario libre y el valor 1 para representar un horario ocupado.

## Programación Orientada a Objetos

El sistema incorpora las siguientes clases:

- **Paciente:** administra la información personal del paciente.
- **Turno:** organiza los datos relacionados con la consulta médica.
- **Clinica:** gestiona los registros, las consultas y los reportes.

Se aplica encapsulamiento de atributos, propiedades, métodos y validaciones para mantener la integridad de los datos.

## Estructura del proyecto

```text
sistema_turnos_clinica/
├── interfaz/
│   ├── __init__.py
│   └── ventana_principal.py
├── modelos/
│   ├── __init__.py
│   ├── paciente.py
│   └── turno.py
├── servicios/
│   ├── __init__.py
│   └── clinica.py
├── main.py
└── README.md
```

## Tecnologías utilizadas

- Python 3.14.11.
- Tkinter.
- Visual Studio Code.
- Git.
- GitHub.

## Requisitos de ejecución

- Tener Python instalado.
- Contar con la biblioteca Tkinter habilitada.
- Disponer de los archivos del proyecto.

## Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir la terminal.
4. Ejecutar el siguiente comando:

```bash
python main.py
```

Se abrirá la interfaz gráfica del Sistema de Turnos Médicos.

## Pruebas de funcionamiento

Se realizaron pruebas de registro, visualización, búsqueda, generación de reportes, validación de datos, limpieza del formulario y cierre de la aplicación.

También se comprobó que el sistema rechaza cédulas incorrectas, edades negativas, valores de consulta negativos y horarios previamente ocupados.

## Uso de inteligencia artificial

Durante el desarrollo del proyecto se utilizó ChatGPT como herramienta de apoyo para organizar la estructura del programa, generar código, implementar validaciones, diseñar la interfaz gráfica y resolver errores.

Las instrucciones principales estuvieron relacionadas con la creación de clases encapsuladas, el manejo de vectores y matrices, la construcción de la interfaz gráfica con Tkinter y la generación de reportes.

Los resultados fueron verificados mediante la ejecución del programa en Visual Studio Code y la realización de pruebas manuales de funcionamiento.

## Alcance del proyecto

El sistema fue desarrollado con fines académicos. Los datos utilizados durante las demostraciones deben ser ficticios y no corresponder a información clínica real.

## Conclusión

El desarrollo del Sistema de Turnos Médicos permitió aplicar los tipos de datos primitivos y estructurados, la Programación Orientada a Objetos y el control de excepciones en la resolución de un problema práctico.