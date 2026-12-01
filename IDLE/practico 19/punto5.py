import LinkedTree
import punto2

def buscarNodo(T,R): #O(n)
    for v in T.positions():
        if v.element() == R:
            return v
    raise Exception('no se encontró un nodo que contenga el rotulo')

def profundidad(T,v): #O(h)
    if T.is_root(v):
        return 0
    else:
        return 1 + profundidad(T,T.parent(v))

def profundidad_rotulo(A,R): #O(n)+O(h) = O(n) porque primero busca el nodo recorriendo a lo sumo todos los nodos y despues calcula la profundidad
    nodo = buscarNodo(A,R)
    return profundidad(A,nodo)
