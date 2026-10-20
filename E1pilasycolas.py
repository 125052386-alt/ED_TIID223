""" Ejercicio 1. Colas
Escribe un programa en Python que genere un menú con las siguientes opciones:
1. Insertar cola
2. Borrar en cola
3. Listar cola
4. Salir
La primera opción permite ingresar en la cola un número solicitado al usuario. La segunda opción permite sacar el
primer elemento de la cola. La tercera muestra la lista completa actual y con 4 se sale del programa.
Ejercicio 2. Pilas
Repetir el ejercicio anterior pero ahora deberá permitir trabajar los elementos como una pila, donde se agreguen a
la pila, se quiten y se listen.
**Cada programa deberá preguntar si se desea ejecutar nuevamente el programa. """
from collections import deque


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Entrada inválida. Debe ingresar un número.")


def ingresar_nuevamente():
    respuesta = input("¿Desea ejecutar nuevamente este programa? (s/n): ")
    return respuesta.strip().lower() in ("s", "si", "sí")


def ejecutar_cola():
    repetir = True
    while repetir:
        cola = deque()
        while True:
            print("------------------------------------------")
            print("Ejercicio 1. Colas")
            print("1.-Insertar cola")
            print("2.-Borrar en cola")
            print("3.-Listar cola")
            print("4.-Salir")
            op = leer_entero("Ingrese la opcion deseada: ")

            if op == 1:
                elemento = leer_entero("Ingrese el elemento a insertar: ")
                cola.append(elemento)
                print("Elemento insertado en la cola")
            elif op == 2:
                if cola:
                    print("Elemento borrado de la cola:", cola.popleft())
                else:
                    print("La cola está vacía")
            elif op == 3:
                print("Elementos en la cola:", list(cola))
            elif op == 4:
                break
            else:
                print("Opción no válida.")

        repetir = ingresar_nuevamente()


def ejecutar_pila():
    repetir = True
    while repetir:
        pila = []
        while True:
            print("------------------------------------------")
            print("Ejercicio 2. Pilas")
            print("1.-Insertar pila")
            print("2.-Borrar en pila")
            print("3.-Listar pila")
            print("4.-Salir")
            op = leer_entero("Ingrese la opcion deseada: ")

            if op == 1:
                elemento = leer_entero("Ingrese el elemento a insertar: ")
                pila.append(elemento)
                print("Elemento insertado en la pila")
            elif op == 2:
                if pila:
                    print("Elemento borrado de la pila:", pila.pop())
                else:
                    print("La pila está vacía")
            elif op == 3:
                print("Elementos en la pila:", pila)
            elif op == 4:
                break
            else:
                print("Opción no válida.")

        repetir = ingresar_nuevamente()


while True:
    print("------------------------------------------")
    print("1.-Ejercicio 1. Colas")
    print("2.-Ejercicio 2. Pilas")
    print("3.-Salir")

    opcion = leer_entero("Ingrese la opcion deseada: ")

    if opcion == 1:
        ejecutar_cola()
    elif opcion == 2:
        ejecutar_pila()
    elif opcion == 3:
        print("Saliendo del programa")
        break
    else:
        print("Opción no válida.")
