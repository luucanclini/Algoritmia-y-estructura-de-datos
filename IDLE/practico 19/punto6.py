def altura(T,v): #O(n)
    if T.is_leaf(v):
        return 0
    else:
        h = 0
        for w in T.children(v):
            h = max(h,altura(T,w))
        return 1+h

def buscarNodo(A,R): #O(n)
    for v in A.positions():
        if v.element() == R:
            return v
    return None

def alturaPorRotulo(A,R):
    nodo = buscarNodo(A,R)
    if nodo == None:
        return None
    return (altura(A,nodo))

# buscarNodo: O(n) + altura: O(n) -> Tiempo total: O(n)
