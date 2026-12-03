def sumar_matrices(m1, m2):
  res = m1.copy()
  for clave, valor in m2.items():
    suma = res.get(clave, 0) + valor
    if suma != 0:
      res[clave] = suma
    elif clave in res:
      del res[clave]
  return res


def imprimir_matriz(m, filas, cols):
  for i in range(filas):
    for j in range(cols):
      print(m.get((i, j), 0), end="\t")
    print()


m1 = {(0, 1): 5, (1, 3): -2, (2, 2): 8, (4, 0): 3}

m2 = {(0, 1): 4, (1, 3): 2, (3, 4): 7, (4, 0): -1}

m_suma = sumar_matrices(m1, m2)

print("Componentes no nulas:")
print("Matriz 1:", m1.items())
print("Matriz 2:", m2.items())
print("Suma:", m_suma.items())

print("\nMatriz 1:")
imprimir_matriz(m1, 5, 5)

print("\nMatriz 2:")
imprimir_matriz(m2, 5, 5)

print("\nMatriz Suma:")
imprimir_matriz(m_suma, 5, 5)