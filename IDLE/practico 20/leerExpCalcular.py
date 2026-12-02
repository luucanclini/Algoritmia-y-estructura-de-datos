from LinkedBinaryTree import LinkedBinaryTree
from ArrayStack import ArrayStack
from ArrayQueue import ArrayQueue

def visitar(T,v): #O(1)
    return v.element() #c1

def posorden(T,v,lista):
    if T.has_left(v): #c2
        posorden(T,T.left(v),lista) #T(n_left) = O(n)
    if T.has_right(v): #c5
        posorden(T,T.right(v),lista) #T(n_right) = O(n)
    lista.append(visitar(T,v)) #c3
    return lista #c4

# T(n_total) = c2 + max(T(n_left),0) + c5 + max(T(n_right),0) + c3 + c1 + c4 = O(n)
        
#evaluamos la exp polaca inversa-------------------------
def evaluar(expr): #esta valia O(n) por el analisis del profe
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
#toda la creacion del arbol vale O(1)

def evaluar_arbol(A): # Recibe el árbol A por parámetro
    if A.is_empty(): #b1
        return 0 #b2
    lista = []#b3
    exp = posorden(A, A.root(), lista) #b4 + T(preorden)
    return evaluar(exp) #b5

#T_evaluarArbol = b1+b2+b3+b4+O(n)+b5 = O(n)

print(evaluar_arbol(A))
