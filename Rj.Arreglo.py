""" Ejemplo de arreglo Bidimensional """

""" matriz = [
    [1, 2, 3],
    [4, 5, 6]
]
print("Mostra Matriz")
for fila in matriz:
    print(fila)

print("Mostrar fila 0")
print(matriz[0]) 

print("Mostrar Mostar arreglo de fila 1 columna 2")
print(matriz[1][2])  

print("elimina el elemento 3 de la primera fila")
matriz[0].pop(2)  
print(matriz) """

""" Ejemplo de Colas """
""" from collections import deque 

cola=deque(["Ana", "Carlos"])

cola.append("Andres")
cola.append("Jorge")

atendido=cola.popleft()
print(f"se atendio a: {atendido}")

print("cola restante:",cola) 


atendido=cola.popleft()
print(f"se atendio a: {atendido}")

print("cola restante:",cola)  """

""" Ejemplo de pilas """

""" historial=[]
historial.append("google.com")
historial.append("youtube.com")
historial.append("github.com")
print("historial:",historial)

pagina_actual=historial[2]
print("Pagina actual",pagina_actual)

pagina_salidad=historial.pop()
print("saliendo de: ",pagina_salidad)

print("Historial actualizado: ", historial) """

""" Listas enlazadas """
""" 
class Nodo:
    def __init__(self,dato):
        self.dato = dato
        self.siguiente = None

class LinkedList:
    def __init__(self):
        self.head = None


#agregar y mostrar elelmentos

    def agregar(self,dato):
        nuevo = Nodo(dato) #creamos un nuevo nodo con el dato
        if not self.head:   #la cabeza pasa a ser el nodo creado (nuevo)
            self.head = nuevo
        else:  #vamos a recorrer desde la cabeza hasta el nodo que su siguiente dato sea None
            actual = self.head
            while actual.siguiente:
              actual = actual.siguiente
            actual.siguiente = nuevo


            #mostrar elementos
    def mostrar(self):
        actual = self.head
        print("Cancion actual: ", actual.dato, "\n")
        print("Pila de reproduccion:")

        while actual:  #recorremos desde la cabeza hasta que el ultimo sea None
            print("",actual.dato,"\n", end=" -> ")
            actual = actual.siguiente
        print("Fin de la lista de reproduccion")


    def eliminar(self,dato):
        actual = self.head
        anterior = None
        while actual and actual.dato != dato: #recorremos la lista nodo por nodo hasta encontrar el que queremos borrar
            #si lo encontramos "actual" se queda apuntando a ese nodo, y si no lo encontramos  acta termina en None
            anterior = actual
            actual = actual.siguiente
        if not actual:
            return
        if not anterior: #significa que el nodo a eliminar es la cabeza
            self.head = actual.siguiente

        else:
            anterior.siguiente = actual.siguiente



lista = LinkedList()
lista.agregar("Nos hizo falta tiempo - Luis Miguel")
lista.agregar("Cuestion de piel - Luis Miguel")
lista.agregar("Me niego a estar solo - Luis Miguel")
lista.agregar("Yo se que volveras - Luis Miguel")
lista.agregar("Un te amo - Luis Miguel")


lista.mostrar()

 """

