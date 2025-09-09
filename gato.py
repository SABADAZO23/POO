class gato: 
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edadd = edad
        self.estado = "Feliz"
    def maullar(self):
        print(f"{self.nombre} dice Miau miau esta {self.estado}")
        