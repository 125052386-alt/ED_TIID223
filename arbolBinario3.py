from collections import deque


class Nodo:
    def __init__(self, valor):
        self.valor=valor
        self.izquierda=None
        self.derecha=None

raiz=Nodo(int(input('valor de raiz:')))

arbol=deque([raiz])
nivel=1
while True:

    if not arbol:
        print("No hay más nodos pendientes en el árbol.")
        break

    actual= arbol[0]
    op = input("Nodo Actual["+ str(nivel) +"] - ¿Agregar (i)izquierda, (d)derecha, (s)siguiente nodo, (t)terminar: ")

    if op=="i":
        valor=int(input('->Valor para el hijo izquierdo: '))
        actual.izquierda = Nodo(valor)
        arbol.append(
                actual.izquierda
            )

    if op=="d":
        valor=int(input('->Valor para el hijo derecho: '))
        actual.derecha = Nodo(valor)
        arbol.append(
                actual.derecha
            )
    if op=="s":
        nivel=nivel+1
        arbol.popleft()

    if op=="t":
        break

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("    "* nivel + prefijo+str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel +1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1,"Derecha: ")

imprimir_arbol(raiz)





