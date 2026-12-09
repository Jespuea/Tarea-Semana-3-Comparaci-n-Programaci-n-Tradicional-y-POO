# Archivo: programacion_tradicional/tradicional.py
# Enfoque: Programación Tradicional (uso de variables, estructuras básicas y funciones)


def registrar_mascota():
    """
    Solicita al usuario los datos básicos de una mascota por teclado
    y los devuelve almacenados en un diccionario.
    """
    print("\n--- Registro de Mascota (Programación Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")

    # Validación básica para asegurar que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero para la edad.")

    # Se retornan los datos agrupados sin utilizar clases ni objetos
    mascota = {"nombre": nombre, "especie": especie, "edad": edad}
    return mascota


def mostrar_informacion(mascota):
    """
    Recibe los datos de una mascota y los imprime de forma organizada en consola.
    """
    print("\n--- Información de la Mascota Registrada ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} año(s)")
    print("--------------------------------------------")


def main():
    """
    Función principal que controla el flujo de ejecución del programa.
    """
    # Registro de la primera mascota
    datos_mascota_1 = registrar_mascota()
    mostrar_informacion(datos_mascota_1)

    # Registro de una segunda mascota para comparar la gestión de datos
    datos_mascota_2 = registrar_mascota()
    mostrar_informacion(datos_mascota_2)


# Punto de entrada del programa
if __name__ == "__main__":
    main()