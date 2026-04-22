import tkinter as Ventana

class Inicio_sesion:
    def __init__(self, color):
        self.color = color
        self.nombre = ""
        self.edad = ""
        self.formulario = Ventana.Tk()
        self.formulario.title("Formulario")
        self.formulario.geometry("300x300")
        self.formulario.config(bg=self.color)
    
    def ejecutar_preguntas(self):
        # Nombre
        Ventana.Label(self.formulario, text="Nombre:", bg=self.color).pack()
        self.entry_nombre = Ventana.Entry(self.formulario)
        self.entry_nombre.pack()
        # Edad
        Ventana.Label(self.formulario, text="Edad:", bg=self.color).pack()
        self.entry_edad = Ventana.Entry(self.formulario)
        self.entry_edad.pack()
        # Mensaje
        self.label_mensaje = Ventana.Label(self.formulario, text="", bg=self.color)
        self.label_mensaje.pack()
        # Botones
        Ventana.Button(self.formulario, text="Guardar",command=self.guardar).pack()
        Ventana.Button(self.formulario, text="Limpiar",command=self.limpiar).pack()
        Ventana.Button(self.formulario, text="Mostrar",command=self.mostrar).pack()
        return self.formulario
    def guardar(self):
        nombre = self.entry_nombre.get()
        edad = self.entry_edad.get()
        if nombre == "" or edad == "":
            self.label_mensaje.config(text="Campos vacíos")
        else:
            self.nombre = nombre
            self.edad = edad
            self.label_mensaje.config(text="Datos guardados")
    def limpiar(self):
        self.entry_nombre.delete(0, Ventana.END)
        self.entry_edad.delete(0, Ventana.END)
        self.label_mensaje.config(text="Campos limpiados")
    def mostrar(self):
        if self.nombre == "" or self.edad == "":
            self.label_mensaje.config(text="No hay datos guardados")
        else:
            mensaje = f"Nombre: {self.nombre}, Edad: {self.edad}"
            # Consola
            print(mensaje)
            # Interfaz
            self.label_mensaje.config(text=mensaje)