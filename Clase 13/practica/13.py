# Definición de n: valor del número entero 'n' recibido por parámetro (n >= 0).
# Peor caso: no depende de los datos, el bucle siempre ejecuta n iteraciones.

def factorial(n):
    prod = 1                     # c1
    for i in range(1, n+1):      # n iteraciones
        prod = prod * i          # c2
    return prod                  # c3

# a) Tiempo de ejecución T(n):
#    T(n) = c1 + n * c2 + c3

# b) Orden del tiempo de ejecución (acotando cada instrucción básica por C):
#    T(n) <= C + n * C + C = (n + 2) * C = O(n)

# Definición de n: longitud de la lista 'a' (len(a)).
# Peor caso: la lista está ordenada al revés (de mayor a menor). En ese caso
#            siempre entra al 'if a[j] > a[j+1]' para intercambiar, 'swapped'
#            queda en True y nunca corta temprano en 'if not swapped: return'.

def bubble_sort(a):
    n = len(a)                                  # c1
    for i in range(n-1, 0, -1):                 # i va de n-1 hasta 1 (n-1 iteraciones)
        swapped = False                         # c2
        for j in range(0, i):                   # i iteraciones (depende de i)
            if a[j] > a[j+1]:                   # c3
                a[j], a[j+1] = a[j+1], a[j]     # c4 (2 asignaciones)
                swapped = True                  # c5
        if not swapped:                         # c6
            return                              # c7

# a) Tiempo de ejecución T(n):
#    T(n) = c1 + sum_{i=1}^{n-1} ( c2 + sum_{j=0}^{i-1} (c3 + max(c4 + c5, 0)) + c6 + max(c7, 0) )

#    En el peor caso (siempre intercambia y nunca entra al return intermedio):
#    T(n) = c1 + sum_{i=1}^{n-1} ( c2 + c6 + i * (c3 + c4 + c5) )
#         = c1 + (n - 1) * (c2 + c6) + (c3 + c4 + c5) * sum_{i=1}^{n-1} i
#         = c1 + (n - 1) * (c2 + c6) + (c3 + c4 + c5) * ((n - 1) * n / 2)

# b) Orden del tiempo de ejecución (acotando cada instrucción por C; c4 = 2C):
#    T(n) <= C + (n - 1) * (2C) + 4C * ((n^2 - n) / 2)
#         =  C + 2Cn - 2C + 2Cn^2 - 2Cn
#         =  2C * n^2 - C = O(n^2)


# Definición de n: valor absoluto del número entero recibido (n = |num|).
# Peor caso: 'num' es negativo (entra también al primer 'if'). En cada vuelta
#            del 'while', 'num //= 10' divide por 10 hasta llegar a 0, dando
#            floor(log10(n)) + 1 iteraciones.
#            (Nota: si se define n = cantidad de dígitos de 'num', el while da
#            n vueltas y el orden queda O(n)).

def cant_digitos(num):
    if num < 0:                  # c1
        num = -num               # c2
    while num > 0:               # floor(log10(n)) + 1 iteraciones
        d = num % 10             # c3
        num //= 10               # c4
        print(d)                 # c5
    return num                   # c6

# a) Tiempo de ejecución T(n):
#    T(n) = c1 + max(c2, 0) + (floor(log10(n)) + 1) * (c3 + c4 + c5) + c6

#    En el peor caso (num < 0):
#    T(n) = c1 + c2 + (floor(log10(n)) + 1) * (c3 + c4 + c5) + c6

# b) Orden del tiempo de ejecución (acotando cada instrucción por C):
#    T(n) <= 2C + (log10(n) + 1) * 3C + C = O(log n)


# Definición de n: valor del entero 'n' recibido por parámetro (n >= 3).
# Peor caso: 'n' es un número primo. Nunca se cumple 'n % i == 0', por lo que
#            nunca sale temprano por 'return False' y completa todas las
#            iteraciones del 'for' (desde 2 hasta n-2 inclusive -> n - 3 vueltas).

def es_primo(n):
    for i in range(2, n-1):      # n - 3 iteraciones
        if (n % i == 0):         # c1
            return False         # c2
    return True                  # c3

# a) Tiempo de ejecución T(n):
#    T(n) = (n - 3) * (c1 + max(c2, 0)) + c3

#    En el peor caso (n es primo, nunca entra al if):
#    T(n) = (n - 3) * c1 + c3

# b) Orden del tiempo de ejecución (acotando cada instrucción por C):
#    T(n) <= (n - 3) * C + C = C * n - 2C = O(n)

# Definición de n: cantidad de filas y columnas asumiendo matrices cuadradas
#                  de n x n para expresarlo en función de n (si son matrices
#                  rectangulares de n filas y m columnas, depende de n y m).
# Peor caso: no tiene cortes tempranos, siempre recorre las n * m celdas.
#            crear_matriz(n, m) inicializa n * m posiciones -> c3 * n * m.

def suma(a, b):
    n = cant_filas(a)                  # c1
    m = cant_cols(a)                   # c2
    res = crear_matriz(n, m)           # c3 * n * m
    for i in range(n):                 # n iteraciones
        for j in range(m):             # m iteraciones
            res[i][j] = a[i][j] + b[i][j]  # c4
    return res                         # c5

# a) Tiempo de ejecución T(n):
#    En general (n x m):
#    T(n, m) = c1 + c2 + c3 * n * m + sum_{i=0}^{n-1} sum_{j=0}^{m-1} c4 + c5
#            = c1 + c2 + (c3 + c4) * n * m + c5

#    Para matrices cuadradas (m = n):
#    T(n) = c1 + c2 + (c3 + c4) * n^2 + c5

# b) Orden del tiempo de ejecución (acotando cada instrucción por C):
#    T(n) <= C + C + 2C * n^2 + C = 2C * n^2 + 3C = O(n^2)
#    (Si las dimensiones son distintas n x m, el orden es O(n * m)).