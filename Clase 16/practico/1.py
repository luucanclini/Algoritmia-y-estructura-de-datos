from ArrayStack import ArrayStack
from ArrayQueue import ArrayQueue

def evaluar(expr):
    pila = ArrayStack()

    for elemento in expr:
        if elemento in '+-/*':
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

exp1 = ['2', '3', '+', '4', '1', '-', '*'] # Tiene que dar 15
exp2 = ['5', '2', '+', '3', '/']            # Tiene que dar 2.33333
exp3 = ['*', '2', '3', '*', '+']            
exp4 = ['4', '5', '+', '6']

print(evaluar(exp3))
