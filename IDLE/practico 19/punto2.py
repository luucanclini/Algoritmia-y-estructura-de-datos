import LinkedTree
import ArrayQueue

def visitar(T,v):
    print (v.element())

def inorder_rec(T,v):
    if T.is_leaf(v):
        visitar(T,v)
    else:
        hijos = list(T.children(v))
        w = hijos.pop(0)
        inorder_rec(T,w)
        visitar(T,v)
        while len(hijos)> 0:
            w = hijos.pop(0)
            inorder_rec(T,w)

def inorder(A):
    if not A.is_empty():
        inorder_rec(A, A.root())

def postorden(T,v):
    hijos = list(T.children(v))
    for w in hijos:
        postorden(T,w)
    visitar(T,v)

def postordenShell(T):
    if not T.is_empty():
        postorden(T, T.root())

def niveles(T):
    if not T.is_empty():
        cola = ArrayQueue()
        cola.enqueue(T.root())
        cola.enqueue(None)
        
        while not cola.is_empty():
            v = cola.dequeue()
            if v is not None:
                print(v.element(), end=' ')
                for w in T.children(v):
                    cola.enqueue(w)
            else:
                print()
                if not cola.is_empty():
                    cola.enqueue(None)
