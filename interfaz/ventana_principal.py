
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from modelos.paciente import Paciente
from modelos.turno import Turno
from servicios.clinica import Clinica


class VentanaPrincipal:

    def __init__(self, ventana):

        self.ventana = ventana
        self.clinica = Clinica()

        self.ventana.title("Sistema de Turnos Médicos")
        self.ventana.geometry("1000x650")
        self.ventana.minsize(850, 600)
        self.ventana.configure(bg="#F0F4F8")

        # Variables del formulario.
        self.cedula = tk.StringVar()
        self.nombres = tk.StringVar()
        self.edad = tk.StringVar()
        self.especialidad = tk.StringVar()
        self.dia = tk.StringVar()
        self.hora = tk.StringVar()
        self.valor = tk.StringVar()
        self.prioritario = tk.BooleanVar(value=False)

        self.configurar_estilos()
        self.crear_interfaz()

    def configurar_estilos(self):

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=8
        )

        estilo.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=28
        )

        estilo.configure(
            "Treeview.Heading",
            background="#176B87",
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

    def crear_interfaz(self):

        # Encabezado principal.
        encabezado = tk.Frame(
            self.ventana,
            bg="#123653"
        )
        encabezado.pack(fill="x")

        tk.Label(
            encabezado,
            text="SISTEMA DE TURNOS MÉDICOS",
            font=("Segoe UI", 21, "bold"),
            bg="#123653",
            fg="white"
        ).pack(pady=(12, 2))

        tk.Label(
            encabezado,
            text="Gestión de pacientes y consultas médicas",
            font=("Segoe UI", 11),
            bg="#123653",
            fg="#DCE6EF"
        ).pack(pady=(0, 12))

        # Formulario de registro.
        formulario = ttk.LabelFrame(
            self.ventana,
            text="Registro de pacientes y turnos",
            padding=15
        )
        formulario.pack(fill="x", padx=15, pady=10)

        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        ttk.Label(formulario, text="Cédula:").grid(
            row=0, column=0, padx=5, pady=6, sticky="w"
        )

        ttk.Entry(
            formulario, textvariable=self.cedula
        ).grid(row=0, column=1, sticky="ew", padx=5)

        ttk.Label(formulario, text="Nombres:").grid(
            row=0, column=2, padx=5, sticky="w"
        )

        ttk.Entry(
            formulario, textvariable=self.nombres
        ).grid(row=0, column=3, sticky="ew", padx=5)

        ttk.Label(formulario, text="Edad:").grid(
            row=1, column=0, padx=5, pady=6, sticky="w"
        )

        ttk.Entry(
            formulario, textvariable=self.edad
        ).grid(row=1, column=1, sticky="ew", padx=5)

        ttk.Label(formulario, text="Especialidad:").grid(
            row=1, column=2, padx=5, sticky="w"
        )

        ttk.Combobox(
            formulario,
            textvariable=self.especialidad,
            values=Turno.ESPECIALIDADES,
            state="readonly"
        ).grid(row=1, column=3, sticky="ew", padx=5)

        ttk.Label(formulario, text="Día:").grid(
            row=2, column=0, padx=5, pady=6, sticky="w"
        )

        ttk.Combobox(
            formulario,
            textvariable=self.dia,
            values=Turno.DIAS,
            state="readonly"
        ).grid(row=2, column=1, sticky="ew", padx=5)

        ttk.Label(formulario, text="Hora:").grid(
            row=2, column=2, padx=5, sticky="w"
        )

        ttk.Combobox(
            formulario,
            textvariable=self.hora,
            values=Turno.HORARIOS,
            state="readonly"
        ).grid(row=2, column=3, sticky="ew", padx=5)

        ttk.Label(formulario, text="Valor de consulta ($):").grid(
            row=3, column=0, padx=5, pady=6, sticky="w"
        )

        ttk.Entry(
            formulario, textvariable=self.valor
        ).grid(row=3, column=1, sticky="ew", padx=5)

        ttk.Checkbutton(
            formulario,
            text="Atención prioritaria",
            variable=self.prioritario
        ).grid(row=3, column=3, sticky="w", padx=5)

        # Botones principales.
        botones = tk.Frame(
            self.ventana, bg="#F0F4F8"
        )
        botones.pack(fill="x", padx=15, pady=5)

        opciones = [
            ("Registrar", self.registrar),
            ("Visualizar", self.visualizar),
            ("Consultar", self.consultar),
            ("Reporte", self.mostrar_reporte),
            ("Limpiar", self.limpiar),
            ("Salir", self.salir)
        ]

        for texto, comando in opciones:

            ttk.Button(
                botones,
                text=texto,
                command=comando
            ).pack(side="left", expand=True, fill="x", padx=3)

        # Tabla de turnos registrados.
        contenedor = ttk.LabelFrame(
            self.ventana,
            text="Turnos registrados",
            padding=10
        )
        contenedor.pack(
            fill="both", expand=True, padx=15, pady=10
        )

        columnas = (
            "cedula", "nombres", "edad",
            "especialidad", "dia", "hora",
            "valor", "prioridad"
        )

        self.tabla = ttk.Treeview(
            contenedor,
            columns=columnas,
            show="headings"
        )

        titulos = [
            "Cédula", "Nombres", "Edad",
            "Especialidad", "Día", "Hora",
            "Valor ($)", "Prioridad"
        ]

        anchos = [105, 150, 45, 135, 85, 65, 75, 75]

        for columna, titulo, ancho in zip(
            columnas, titulos, anchos
        ):
            self.tabla.heading(columna, text=titulo)
            self.tabla.column(
                columna, width=ancho, anchor="center"
            )

        barra = ttk.Scrollbar(
            contenedor,
            orient="vertical",
            command=self.tabla.yview
        )

        self.tabla.configure(yscrollcommand=barra.set)

        barra.pack(side="right", fill="y")
        self.tabla.pack(fill="both", expand=True)

        self.estado = tk.StringVar(
            value="Sistema listo | 0 turnos registrados"
        )

        tk.Label(
            self.ventana,
            textvariable=self.estado,
            bg="#123653",
            fg="white",
            anchor="w",
            padx=10,
            pady=7
        ).pack(fill="x")

        self.ventana.protocol(
            "WM_DELETE_WINDOW", self.salir
        )

    # Registrar un turno médico.
    def registrar(self):

        try:

            paciente = Paciente(
                self.cedula.get(),
                self.nombres.get(),
                self.edad.get(),
                self.prioritario.get()
            )

            codigo = "P" if paciente.prioritario else "N"

            turno = Turno(
                paciente,
                self.especialidad.get(),
                self.dia.get(),
                self.hora.get(),
                self.valor.get(),
                codigo
            )

            mensaje = self.clinica.registrar_turno(turno)

            messagebox.showinfo("Registro exitoso", mensaje)

            self.visualizar()
            self.limpiar()

        except ValueError as error:

            messagebox.showerror(
                "Error de validación", str(error)
            )

    # Mostrar registros en la tabla.
    def cargar_tabla(self, turnos):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        for turno in turnos:

            paciente = turno.paciente

            self.tabla.insert(
                "",
                "end",
                values=(
                    paciente.cedula,
                    paciente.nombres,
                    paciente.edad,
                    turno.especialidad,
                    turno.dia,
                    turno.hora,
                    f"{turno.valor_consulta:.2f}",
                    "Sí" if paciente.prioritario else "No"
                )
            )

        self.estado.set(
            f"Registros mostrados: {len(turnos)} | "
            f"Total: {len(self.clinica.listar_turnos())}"
        )

    # Visualizar todos los turnos.
    def visualizar(self):

        self.cargar_tabla(
            self.clinica.listar_turnos()
        )

    # Consultar por nombre o cédula.
    def consultar(self):

        criterio = simpledialog.askstring(
            "Consultar turnos",
            "Ingrese la cédula o el nombre del paciente:"
        )

        if criterio is None:
            return

        try:

            resultados = self.clinica.consultar_turnos(
                criterio
            )

            self.cargar_tabla(resultados)

            if not resultados:
                messagebox.showinfo(
                    "Consulta",
                    "No se encontraron registros."
                )

        except ValueError as error:

            messagebox.showerror("Error", str(error))

    # Mostrar reporte y matriz de disponibilidad.
    def mostrar_reporte(self):

        reporte = tk.Toplevel(self.ventana)
        reporte.title("Reporte de disponibilidad")
        reporte.geometry("720x500")
        reporte.configure(bg="#F0F4F8")

        tk.Label(
            reporte,
            text="REPORTE DE TURNOS MÉDICOS",
            font=("Segoe UI", 17, "bold"),
            bg="#123653",
            fg="white",
            pady=12
        ).pack(fill="x")

        marco = tk.Frame(reporte, bg="#F0F4F8")
        marco.pack(padx=10, pady=15)

        dias = self.clinica.obtener_dias()
        horarios = self.clinica.obtener_horarios()
        matriz = self.clinica.obtener_matriz()

        tk.Label(
            marco,
            text="Día / Hora",
            bg="#123653",
            fg="white",
            width=13
        ).grid(row=0, column=0, padx=2, pady=2)

        for j, hora in enumerate(horarios):

            tk.Label(
                marco,
                text=hora,
                bg="#176B87",
                fg="white",
                width=11
            ).grid(row=0, column=j+1, padx=2, pady=2)

        for i, dia in enumerate(dias):

            tk.Label(
                marco,
                text=dia,
                bg="#176B87",
                fg="white",
                width=13
            ).grid(row=i+1, column=0, padx=2, pady=2)

            for j, estado in enumerate(matriz[i]):

                color = "#FECACA" if estado else "#BBF7D0"
                texto = "1 - Ocupado" if estado else "0 - Libre"

                tk.Label(
                    marco,
                    text=texto,
                    bg=color,
                    width=11,
                    pady=5
                ).grid(
                    row=i+1, column=j+1, padx=2, pady=2
                )

        tk.Label(
            reporte,
            text=self.clinica.generar_reporte(),
            font=("Segoe UI", 11),
            justify="left",
            bg="#F0F4F8"
        ).pack(pady=5)

        ttk.Button(
            reporte,
            text="Cerrar reporte",
            command=reporte.destroy
        ).pack(pady=10)

    # Limpiar los campos del formulario.
    def limpiar(self):

        self.cedula.set("")
        self.nombres.set("")
        self.edad.set("")
        self.especialidad.set("")
        self.dia.set("")
        self.hora.set("")
        self.valor.set("")
        self.prioritario.set(False)

    # Cerrar el programa.
    def salir(self):

        respuesta = messagebox.askyesno(
            "Salir",
            "¿Desea salir del sistema?\n"
            "Los registros de esta sesión se perderán."
        )

        if respuesta:
            self.ventana.destroy()
