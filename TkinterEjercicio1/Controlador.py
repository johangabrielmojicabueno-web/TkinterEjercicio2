from Modelo import Usuario, Cliente
from Vista import Vista
import tkinter as tk

class Controlador:
    def __init__(self, root):
        self.vista = Vista(root)
        self.vista.btn_login.config(command=self.login)
        self.vista.btn_guardar.config(command=self.registrar)

    def login(self):
        usuario = self.vista.usuario_entry.get()
        password = self.vista.password_entry.get()

        if usuario and password:
            self.vista.mensaje.config(text="Login exitoso")
        else:
            self.vista.mensaje.config(text="Campos vacíos")

    def registrar(self):
        nombre = self.vista.nombre_entry.get()
        documento = self.vista.doc_entry.get()
        ciudad = self.vista.ciudad_combo.get()

        if nombre and documento and ciudad:
            cliente = Cliente(nombre, documento, ciudad)
            self.vista.mensaje.config(text="Cliente registrado")
        else:
            self.vista.mensaje.config(text="Complete todos los campos")