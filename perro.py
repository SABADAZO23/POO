class perro: 
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.estado = "feliz"
    def ladrar(self):
        print(f"{self.nombre} dice: Guau guau creo que esta{self.estado}")

