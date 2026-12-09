# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

* **Estudiante:** Jairo Eduardo Espinoza Mazacon
* **Asignatura:** Programación Orientada a Objetos
* **Carrera:** Tecnologías de la Información – Universidad Estatal Amazónica

---

## Descripción del Proyecto

Este repositorio contiene dos implementaciones en Python que resuelven un mismo problema: **un sistema básico de registro y visualización de mascotas** (manejando nombre, especie y edad), desarrollado bajo dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**
   Resuelve el problema mediante funciones independientes (`registrar_mascota()`, `mostrar_informacion()` y `main()`) y estructuras de datos simples (diccionarios y variables). Los datos viajan como argumentos entre funciones sin estar vinculados a una entidad propia.

2. **Programación Orientada a Objetos (`programacion_poo/`):**
   Modulariza la solución en dos archivos:
   * `mascota.py`: Define la clase `Mascota`, abstrayendo los atributos (`nombre`, `especie`, `edad`) y los métodos (`mostrar_informacion()`, `hacer_sonido()`).
   * `main.py`: Importa la clase, instancia al menos dos objetos independientes y ejecuta sus métodos.

---

## Reflexión: Diferencias entre Programación Tradicional y POO

Al implementar el mismo sistema con ambos enfoques, se evidencian las siguientes diferencias clave en la organización y gestión del código:

* **Organización de los datos y la lógica:** En la **Programación Tradicional**, los datos y las funciones están separados; si se desea agregar una nueva característica (como el peso o la raza), se deben modificar las estructuras de datos y actualizar manualmente cada función que los recibe. En la **POO**, los datos (atributos) y las operaciones (métodos) viven juntos dentro de la clase `Mascota`, logrando mayor cohesión.
* **Escalabilidad y reutilización:** Con el enfoque tradicional, manejar decenas de mascotas obliga a gestionar múltiples variables o listas paralelas, aumentando el riesgo de errores. En POO, cada mascota es una instancia independiente creada a partir del mismo molde (`Mascota`), lo que facilita escalar el sistema sin duplicar lógica.
* **Mantenimiento y modularidad:** Separar la definición de la clase (`mascota.py`) de la ejecución principal (`main.py`) permite que el código sea más limpio, legible y fácil de mantener. Si cambia la forma en que una mascota emite un sonido o muestra su ficha, solo se edita la clase sin afectar el flujo del programa principal.