# Archivo: programacion_poo/main.py
# Programa principal que instancia objetos de la clase Mascota y ejecuta sus métodos

from mascota import Mascota


def registrar_datos_por_teclado():
    """
    Función auxiliar para capturar los datos desde consola y devolverlos.
    """
    print("\n--- Ingreso de Datos para Nueva Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (Perro, Gato, Ave, etc.): ")

    while True:
        try:
            edad = int(input("Ingrese la edad (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")

    return nombre, especie, edad


def main():
    print("=== SISTEMA DE GESTIÓN DE MASCOTAS (POO) ===")

    # Creación del primer objeto (instancia) mediante entrada por teclado
    nombre1, especie1, edad1 = registrar_datos_por_teclado()
    mascota_1 = Mascota(nombre1, especie1, edad1)

    # Creación del segundo objeto (instancia) mediante entrada por teclado
    nombre2, especie2, edad2 = registrar_datos_por_teclado()
    mascota_2 = Mascota(nombre2, especie2, edad2)

    # Ejecución de los métodos definidos en cada objeto
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()