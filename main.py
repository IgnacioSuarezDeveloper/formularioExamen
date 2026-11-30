import re
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk


class GestorCitasPeluqueria(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Peluquería - Gestión de citas")
        self.geometry("850x610")
        self.minsize(760, 560)
        self.configure(padx=18, pady=16)

        self.nombre = tk.StringVar()
        self.telefono = tk.StringVar()
        self.servicio = tk.StringVar(value="Corte")
        self.fecha = tk.StringVar()
        self.horario = tk.StringVar(value="09:00")
        self.lavado = tk.BooleanVar()
        self.mascarilla = tk.BooleanVar()

        ttk.Label(
            self, text="Gestión de citas", font=("Segoe UI", 19, "bold")
        ).pack(anchor="w")
        ttk.Label(
            self,
            text="Registra y consulta las citas de la peluquería.",
        ).pack(anchor="w", pady=(2, 14))

        contenido = ttk.Frame(self)
        contenido.pack(fill="both", expand=True)
        contenido.columnconfigure(0, weight=1)
        contenido.rowconfigure(1, weight=1)

        formulario = ttk.LabelFrame(contenido, text="Datos de la cita", padding=12)
        formulario.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        formulario.columnconfigure(1, weight=1)
        formulario.columnconfigure(3, weight=1)

        self._entrada(formulario, "Nombre del cliente", self.nombre, 0, 0)
        self._entrada(formulario, "Teléfono", self.telefono, 0, 2)

        ttk.Label(formulario, text="Servicio").grid(
            row=1, column=0, sticky="w", padx=5, pady=6
        )
        ttk.Combobox(
            formulario,
            textvariable=self.servicio,
            values=("Corte", "Peinado", "Tinte", "Tratamiento"),
            state="readonly",
        ).grid(row=1, column=1, sticky="ew", padx=5, pady=6)

        self._entrada(formulario, "Fecha (dd/mm/aaaa)", self.fecha, 1, 2)

        ttk.Label(formulario, text="Hora").grid(
            row=2, column=0, sticky="nw", padx=5, pady=6
        )
        horas = ttk.Frame(formulario)
        horas.grid(row=2, column=1, columnspan=3, sticky="w", padx=5, pady=4)
        for hora in ("09:00", "11:00", "14:00", "16:00", "18:00"):
            tk.Radiobutton(
                horas, text=hora, variable=self.horario, value=hora
            ).pack(side="left", padx=(0, 12))

        ttk.Label(formulario, text="Adicionales").grid(
            row=3, column=0, sticky="nw", padx=5, pady=6
        )
        adicionales = ttk.Frame(formulario)
        adicionales.grid(row=3, column=1, columnspan=3, sticky="w", padx=5)
        tk.Checkbutton(
            adicionales, text="Lavado", variable=self.lavado
        ).pack(side="left", padx=(0, 12))
        tk.Checkbutton(
            adicionales, text="Mascarilla capilar", variable=self.mascarilla
        ).pack(side="left")

        botones_formulario = ttk.Frame(formulario)
        botones_formulario.grid(
            row=4, column=0, columnspan=4, sticky="e", pady=(10, 0)
        )
        ttk.Button(
            botones_formulario, text="Agregar cita", command=self.agregar_cita
        ).pack(side="left", padx=4)
        ttk.Button(
            botones_formulario, text="Limpiar", command=self.limpiar
        ).pack(side="left", padx=4)

        listado = ttk.LabelFrame(contenido, text="Citas registradas", padding=10)
        listado.grid(row=1, column=0, sticky="nsew")
        listado.columnconfigure(0, weight=1)
        listado.rowconfigure(0, weight=1)

        columnas = ("cliente", "telefono", "servicio", "fecha", "hora", "extras")
        self.tabla = ttk.Treeview(
            listado, columns=columnas, show="headings", selectmode="browse"
        )
        encabezados = {
            "cliente": "Cliente",
            "telefono": "Teléfono",
            "servicio": "Servicio",
            "fecha": "Fecha",
            "hora": "Hora",
            "extras": "Adicionales",
        }
        anchos = {
            "cliente": 140,
            "telefono": 110,
            "servicio": 110,
            "fecha": 100,
            "hora": 75,
            "extras": 150,
        }
        for columna in columnas:
            self.tabla.heading(columna, text=encabezados[columna])
            self.tabla.column(columna, width=anchos[columna], anchor="w")
        self.tabla.grid(row=0, column=0, sticky="nsew")

        desplazamiento = ttk.Scrollbar(
            listado, orient="vertical", command=self.tabla.yview
        )
        desplazamiento.grid(row=0, column=1, sticky="ns")
        self.tabla.configure(yscrollcommand=desplazamiento.set)

        acciones = ttk.Frame(listado)
        acciones.grid(row=1, column=0, columnspan=2, sticky="e", pady=(10, 0))
        ttk.Button(
            acciones, text="Mostrar seleccionada", command=self.mostrar_cita
        ).pack(side="left", padx=4)
        ttk.Button(
            acciones, text="Eliminar seleccionada", command=self.eliminar_cita
        ).pack(side="left", padx=4)

    @staticmethod
    def _entrada(padre, etiqueta, variable, fila, columna):
        ttk.Label(padre, text=etiqueta).grid(
            row=fila, column=columna, sticky="w", padx=5, pady=6
        )
        ttk.Entry(padre, textvariable=variable).grid(
            row=fila, column=columna + 1, sticky="ew", padx=5, pady=6
        )

    def agregar_cita(self):
        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()
        fecha = self.fecha.get().strip()

        # Comprueba los campos obligatorios y sus formatos antes de registrar.
        if not nombre or not telefono or not fecha:
            messagebox.showwarning(
                "Faltan datos",
                "Completa el nombre, el teléfono y la fecha.",
                parent=self,
            )
            return
        if not re.fullmatch(r"[0-9+() -]{7,20}", telefono):
            messagebox.showwarning(
                "Teléfono no válido",
                "Introduce un teléfono válido (7-20 caracteres).",
                parent=self,
            )
            return
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
        except ValueError:
            messagebox.showwarning(
                "Fecha no válida",
                "Usa una fecha existente con el formato dd/mm/aaaa.",
                parent=self,
            )
            return

        extras = [
            nombre_extra
            for nombre_extra, seleccionado in (
                ("Lavado", self.lavado.get()),
                ("Mascarilla", self.mascarilla.get()),
            )
            if seleccionado
        ]
        # La tabla muestra las citas mientras la aplicación está abierta.
        self.tabla.insert(
            "",
            "end",
            values=(
                nombre,
                telefono,
                self.servicio.get(),
                fecha,
                self.horario.get(),
                ", ".join(extras) if extras else "Ninguno",
            ),
        )
        messagebox.showinfo(
            "Cita agregada", "La cita se registró correctamente.", parent=self
        )
        self.limpiar()

    def limpiar(self):
        self.nombre.set("")
        self.telefono.set("")
        self.servicio.set("Corte")
        self.fecha.set("")
        self.horario.set("09:00")
        self.lavado.set(False)
        self.mascarilla.set(False)

    def mostrar_cita(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning(
                "Sin selección", "Selecciona una cita de la tabla.", parent=self
            )
            return
        valores = self.tabla.item(seleccion[0], "values")
        messagebox.showinfo(
            "Detalle de la cita",
            f"Cliente: {valores[0]}\n"
            f"Teléfono: {valores[1]}\n"
            f"Servicio: {valores[2]}\n"
            f"Fecha: {valores[3]} a las {valores[4]}\n"
            f"Adicionales: {valores[5]}",
            parent=self,
        )

    def eliminar_cita(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning(
                "Sin selección", "Selecciona una cita para eliminar.", parent=self
            )
            return
        if messagebox.askyesno(
            "Confirmar eliminación",
            "¿Quieres eliminar la cita seleccionada?",
            parent=self,
        ):
            self.tabla.delete(seleccion[0])


if __name__ == "__main__":
    GestorCitasPeluqueria().mainloop()
