import tkinter as tk
from tkinter import ttk, messagebox
from uuid import UUID

from services.avion_service import AvionService


class AppWindow(tk.Tk):

    def __init__(self, service: AvionService) -> None:
        super().__init__()

        self.service = service
        self.is_to_update_avion = False
        self.avion_uuid_to_update = None
        self.aviones_mostrados = []

        self.title("Sistema de Gestion de Aviones")
        self.geometry("850x720")
        self.resizable(False, False)

        self.create_widget()

    def create_widget(self):

        # Titulo
        tk.Label(
            self,
            text="SISTEMA DE GESTION DE AVIONES",
            font=("Arial", 18, "bold"),
            fg="blue"
        ).grid(
            row=0, column=0, columnspan=4, pady=20
        )

        # Aerolinea - COMBOBOX
        tk.Label(
            self, text="Aerolinea:"
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.entry_aerolinea = ttk.Combobox(
            self,
            values=[
                "Aeronet",
                "American Airlines",
                "Copa Airlines"
            ],
            state="readonly",
            width=30
        )
        self.entry_aerolinea.grid(
            row=1, column=1, padx=10, pady=8, sticky="w"
        )

        # Modelo
        tk.Label(
            self, text="Modelo del avion:"
        ).grid(row=2, column=0, padx=10, pady=8, sticky="w")

        self.entry_modelo = tk.Entry(self, width=33)
        self.entry_modelo.grid(
            row=2, column=1, padx=10, pady=8, sticky="w"
        )

        # Capacidad
        tk.Label(
            self, text="Capacidad:"
        ).grid(row=3, column=0, padx=10, pady=8, sticky="w")

        self.entry_capacidad = tk.Entry(self, width=33)
        self.entry_capacidad.grid(
            row=3, column=1, padx=10, pady=8, sticky="w"
        )

        # Destino - COMBOBOX
        tk.Label(
            self, text="Destino:"
        ).grid(row=4, column=0, padx=10, pady=8, sticky="w")

        self.entry_destino = ttk.Combobox(
            self,
            values=[
                "Santo Domingo",
                "Miami",
                "Panama"
            ],
            state="readonly",
            width=30
        )
        self.entry_destino.grid(
            row=4, column=1, padx=10, pady=8, sticky="w"
        )

        # RADIOBUTTON
        tk.Label(
            self,
            text="Tipo de vuelo:",
            font=("Arial", 10, "bold")
        ).grid(row=5, column=0, padx=10, pady=8, sticky="w")

        self.tipo_vuelo = tk.StringVar(value="Nacional")

        tk.Radiobutton(
            self,
            text="Nacional",
            variable=self.tipo_vuelo,
            value="Nacional"
        ).grid(row=5, column=1, sticky="w")

        tk.Radiobutton(
            self,
            text="Internacional",
            variable=self.tipo_vuelo,
            value="Internacional"
        ).grid(row=5, column=2, sticky="w")

        # CHECKBUTTON
        tk.Label(
            self,
            text="Servicios del avion:",
            font=("Arial", 10, "bold")
        ).grid(row=6, column=0, padx=10, pady=8, sticky="w")

        self.wifi = tk.BooleanVar(value=False)
        self.comida = tk.BooleanVar(value=False)
        self.equipaje = tk.BooleanVar(value=False)

        tk.Checkbutton(
            self,
            text="WiFi",
            variable=self.wifi
        ).grid(row=6, column=1, sticky="w")

        tk.Checkbutton(
            self,
            text="Comida",
            variable=self.comida
        ).grid(row=6, column=2, sticky="w")

        tk.Checkbutton(
            self,
            text="Equipaje",
            variable=self.equipaje
        ).grid(row=6, column=3, sticky="w")

        # BOTONES
        self.insert_btn = tk.Button(
            self,
            text="Registrar avion",
            width=16,
            bg="green",
            fg="white",
            command=self.insert_avion
        )
        self.insert_btn.grid(
            row=7, column=0, padx=8, pady=15
        )

        tk.Button(
            self,
            text="Eliminar",
            width=16,
            bg="red",
            fg="white",
            command=self.delete_avion
        ).grid(row=7, column=1, padx=8, pady=15)

        tk.Button(
            self,
            text="Actualizar",
            width=16,
            bg="blue",
            fg="white",
            command=self.update_avion
        ).grid(row=7, column=2, padx=8, pady=15)

        tk.Button(
            self,
            text="Limpiar",
            width=16,
            command=self.clear_entries
        ).grid(row=7, column=3, padx=8, pady=15)

        # LISTBOX
        tk.Label(
            self,
            text="LISTA DE AVIONES REGISTRADOS",
            font=("Arial", 13, "bold")
        ).grid(
            row=8, column=0, columnspan=4, pady=10
        )

        self.lista = tk.Listbox(
            self,
            width=105,
            height=12,
            font=("Arial", 9)
        )

        self.lista.grid(
            row=9,
            column=0,
            columnspan=4,
            padx=15,
            pady=10
        )

        self.render_data_table()

    # LIMPIAR FORMULARIO
    def clear_entries(self):

        self.entry_aerolinea.set("")
        self.entry_modelo.delete(0, tk.END)
        self.entry_capacidad.delete(0, tk.END)
        self.entry_destino.set("")

        self.tipo_vuelo.set("Nacional")

        self.wifi.set(False)
        self.comida.set(False)
        self.equipaje.set(False)

        self.is_to_update_avion = False
        self.avion_uuid_to_update = None

        self.insert_btn.config(text="Registrar avion")

    # REGISTRAR O ACTUALIZAR
    def insert_avion(self):

        aerolinea = self.entry_aerolinea.get().strip()
        modelo = self.entry_modelo.get().strip()
        capacidad = self.entry_capacidad.get().strip()
        destino = self.entry_destino.get().strip()

        if not aerolinea or not modelo or not capacidad or not destino:
            messagebox.showwarning(
                "Advertencia",
                "Debe completar todos los campos."
            )
            return

        try:
            capacidad = int(capacidad)

            if capacidad <= 0:
                messagebox.showwarning(
                    "Advertencia",
                    "La capacidad debe ser mayor que cero."
                )
                return

        except ValueError:
            messagebox.showerror(
                "Error",
                "La capacidad debe ser un numero entero."
            )
            return

        if self.is_to_update_avion:

            self.service.update_one(
                self.avion_uuid_to_update,
                aerolinea,
                modelo,
                capacidad,
                destino
            )

            messagebox.showinfo(
                "Actualizacion",
                "Avion actualizado correctamente."
            )

        else:

            self.service.create_one(
                aerolinea,
                modelo,
                capacidad,
                destino
            )

            servicios = []

            if self.wifi.get():
                servicios.append("WiFi")

            if self.comida.get():
                servicios.append("Comida")

            if self.equipaje.get():
                servicios.append("Equipaje")

            messagebox.showinfo(
                "Registro exitoso",
                f"Avion registrado correctamente.\n\n"
                f"Tipo de vuelo: {self.tipo_vuelo.get()}\n"
                f"Servicios: {', '.join(servicios) if servicios else 'Ninguno'}"
            )

        self.clear_entries()
        self.render_data_table()

    # MOSTRAR AVIONES EN LISTBOX
    def render_data_table(self):

        self.lista.delete(0, tk.END)

        self.aviones_mostrados = self.service.find_all()

        for avion in self.aviones_mostrados:

            texto = (
                f"Aerolinea: {avion.aerolinea} | "
                f"Modelo: {avion.modelo} | "
                f"Capacidad: {avion.capacidad} | "
                f"Destino: {avion.destino}"
            )

            self.lista.insert(tk.END, texto)

    # ELIMINAR AVION
    def delete_avion(self):

        selection = self.lista.curselection()

        if not selection:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione un avion para eliminar."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminacion",
            "¿Esta seguro de eliminar este avion?"
        )

        if confirmar:

            avion = self.aviones_mostrados[selection[0]]

            self.service.delete_one(avion.uuid)

            self.render_data_table()
            self.clear_entries()

            messagebox.showinfo(
                "Informacion",
                "Avion eliminado correctamente."
            )

    # ACTUALIZAR AVION
    def update_avion(self):

        selection = self.lista.curselection()

        if not selection:
            messagebox.showwarning(
                "Advertencia",
                "Seleccione un avion para actualizar."
            )
            return

        avion = self.aviones_mostrados[selection[0]]

        self.clear_entries()

        self.entry_aerolinea.set(avion.aerolinea)
        self.entry_modelo.insert(0, avion.modelo)
        self.entry_capacidad.insert(0, str(avion.capacidad))
        self.entry_destino.set(avion.destino)

        self.avion_uuid_to_update = avion.uuid
        self.is_to_update_avion = True

        self.insert_btn.config(text="Guardar cambios")
        