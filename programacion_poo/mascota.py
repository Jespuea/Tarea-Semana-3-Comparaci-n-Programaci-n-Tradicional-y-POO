# Archivo: programacion_poo/mascota.py
# Enfoque: Programación Orientada a Objetos (Definición de Clase, Atributos y Métodos)


class Mascota:
    """
    Clase que representa la abstracción de una mascota dentro del sistema.
    Agrupa sus características (atributos) y acciones (métodos).
    """

    def __init__(self, nombre, especie, edad):
        """
        Método constructor que inicializa los atributos de cada objeto Mascota.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """
        Método que muestra en consola los atributos propios de la instancia actual.
        """
        print("\n--- Ficha de Mascota (POO) ---")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} año(s)")
        print("------------------------------")

    def hacer_sonido(self):
        """
        Método que simula el sonido característico según la especie de la mascota.
        """
        especie_normalizada = self.especie.strip().lower()

        if especie_normalizada == "perro":
            sonido = "¡Guau, guau!"
        elif especie_normalizada == "gato":
            sonido = "¡Miau, miau!"
        elif especie_normalizada in ["ave", "pájaro", "loro"]:
            sonido = "¡Pío, pío!"
        else:
            sonido = "emite un sonido característico de su especie."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")