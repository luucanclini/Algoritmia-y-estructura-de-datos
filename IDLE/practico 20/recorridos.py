import LinkedBinaryTree

def visitar(T,v):
    pass

def preorden(T,v):
    visitar(T,v)
    if T.has_left(v):
        preorden(T,T.left(v))
    if T.has_right(v):
        preorden(T,T.right(v))

def posorden(T,v):
    if T.has_left(v):
        posorden(T,T.left(v))
    if T.has_right(v):
        posorden(T,T.right(v))
    visitar(T,v)

def inorden(T,v):
    if T.has_left(v):
        inorden(T,T.left(v))
    visitar(T,v)
    if T.has_right(v):
        inorden(T,T.right(v))
