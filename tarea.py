# Mi clase para la tarea de POO
class Laptop:
    # Atributos de la laptop
    def __init__(self, marca, procesador, ram_gb):
        self.marca = marca
        self.procesador = procesador
        self.ram = ram_gb
        self.encendida = False  # Por defecto viene apagada

    # Método para encender la laptop
    def encender_equipo(self):
        if self.encendida == False:
            self.encendida = True
            print(f"La laptop {self.marca} se está iniciando... ¡Bienvenido!")
        else:
            print("El equipo ya está encendido.")

    # Método para ver las características de cada objeto
    def mostrar_detalles(self):
        print("--- Especificaciones Técnicas ---")
        print("Marca:", self.marca)
        print("Procesador:", self.procesador)
        print("Memoria RAM:", self.ram, "GB")
        if self.encendida:
            print("Estado: Encendida")
        else:
            print("Estado: Apagada")
        print("-" * 30)


# Creación de los dos objetos (mis laptops)
laptop_personal = Laptop("ASUS", "Intel i7", 16)
laptop_trabajo = Laptop("HP", "Ryzen 5", 8)

# Pruebas para verificar que todo funciona bien
print("Probando mi primera laptop:")
laptop_personal.mostrar_detalles()
laptop_personal.encender_equipo()
laptop_personal.mostrar_detalles()

print("\nProbando mi segunda laptop:")
laptop_trabajo.mostrar_detalles()
# Esta la dejamos apagada para ver la diferencia de estados