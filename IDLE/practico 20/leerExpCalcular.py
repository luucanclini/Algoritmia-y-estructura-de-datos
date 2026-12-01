from LinkedBinaryTree import LinkedBinaryTree
from ArrayStack import ArrayStack
from ArrayQueue import ArrayQueue

def visitar(T,v):
    return v.element()

def posorden(T,v,lista):
    if T.has_left(v):
        posorden(T,T.left(v),lista)
    if T.has_right(v):
        posorden(T,T.right(v),lista)
    lista.append(visitar(T,v))
    return lista
        
#evaluamos la exp polaca inversa-------------------------
def evaluar(expr):
    pila = ArrayStack()

    for elemento in expr:
        if str(elemento) in '+-/*':
            if len(pila) < 2:
                raise Exception('Expresión inválida: faltan operandos')

            num2 = pila.pop()
            num1 = pila.pop()

            if elemento == '+':
                valor = num1 + num2
            elif elemento == '-':
                valor = num1 - num2
            elif elemento == '*':
                valor = num1 * num2
            elif elemento == '/':
                if num2 == 0:
                    raise Exception('Error: división por cero')
                valor = num1 / num2

            pila.push(valor)
        else:
            try:
                pila.push(float(elemento))
            except ValueError:
                raise Exception(f'Elemento inválido en la expresión: {elemento}')

    if len(pila) != 1:
        raise Exception('Expresión inválida: quedaron elementos sin operar')

    return pila.pop()

#arbol---------------------------------

A = LinkedBinaryTree()

A.add_root('/')
a1 = A.root()

a2 = A.add_left(a1,'+')
a3 = A.add_right(a1,'-')

a4 = A.add_left(a2,'/')
a5 = A.add_right(a2,5)
a6 = A.add_left(a3,5)
a7 = A.add_right(a3,1)

a8 = A.add_left(a4,18)
a9 = A.add_right(a4,9)

def evaluar_arbol(A): # Recibe el árbol A por parámetro
    if A.is_empty():
        return 0
    lista = []
    exp = posorden(A, A.root(), lista)
    return evaluar(exp)

print(evaluar_arbol(A))
