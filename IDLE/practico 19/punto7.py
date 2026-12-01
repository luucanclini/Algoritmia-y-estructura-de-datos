import LinkedTree


def buscarNodo(A,R):
    for v in A.positions():
        if v.element() == R:
            return v
    return None


def preordenRec(T,v,listado):
    
    listado.append(v.element())
    for w in T.children(v):
        preorden(T,w,listado)
def preorden(T,v):
    listado = []
    if v is not None:
        preordenRec(T,v,listado)
    return listado

def listar(A,R):
    nodo = buscarNodo(A,R)
    if nodo is None:
        return 'no se encontró el rotulo en el arbol'
    return (f'preorden: {preorden(A,nodo)}, niveles: {niveles(A,nodo)}')

def niveles(T,v):
    listado = []
    if not T.is_empty() and v is not None:
        cola = ArrayQueue()
        cola.enqueue(v)
        
        while not cola.is_empty():
            w = cola.dequeue()
            listado.append(w.element())
            if w is not None:
                for u in T.children(w):
                    cola.enqueue(u)
    return listado
