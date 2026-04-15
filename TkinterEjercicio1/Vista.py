import tkinter as tk
from tkinter import ttk

class Vista:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Autenticación")

        self.frame_login = tk.LabelFrame(root, text="Inicio de Sesión")
        self.frame_login.pack(padx=10, pady=10)

        tk.Label(self.frame_login, text="Usuario").grid(row=0, column=0)
        self.usuario_entry = tk.Entry(self.frame_login)
        self.usuario_entry.grid(row=0, column=1)

        tk.Label(self.frame_login, text="Contraseña").grid(row=1, column=0)
        self.password_entry = tk.Entry(self.frame_login, show="*")
        self.password_entry.grid(row=1, column=1)

        self.recordar = tk.BooleanVar()
        tk.Checkbutton(self.frame_login, text="Recordar sesión", variable=self.recordar).grid(row=2, columnspan=2)

        self.btn_login = tk.Button(self.frame_login, text="Ingresar")
        self.btn_login.grid(row=3, column=0)

        self.btn_registro = tk.Button(self.frame_login, text="Registrar")
        self.btn_registro.grid(row=3, column=1)

        # Registro
        self.frame_registro = tk.LabelFrame(root, text="Registro Cliente")
        self.frame_registro.pack(padx=10, pady=10)

        tk.Label(self.frame_registro, text="Nombre").grid(row=0, column=0)
        self.nombre_entry = tk.Entry(self.frame_registro)
        self.nombre_entry.grid(row=0, column=1)

        tk.Label(self.frame_registro, text="Documento").grid(row=1, column=0)
        self.doc_entry = tk.Entry(self.frame_registro)
        self.doc_entry.grid(row=1, column=1)

        tk.Label(self.frame_registro, text="Ciudad").grid(row=2, column=0)
        self.ciudad_combo = ttk.Combobox(self.frame_registro, values=["Cúcuta", "Bogotá", "Medellín"])
        self.ciudad_combo.grid(row=2, column=1)

        self.btn_guardar = tk.Button(self.frame_registro, text="Guardar")
        self.btn_guardar.grid(row=3, columnspan=2)

        self.mensaje = tk.Label(root, text="")
        self.mensaje.pack()
