from ej3 import *

class Poligono():
    def __init__(self):
        self._puntos = []

    def insertarPunto(self, p):
        self._puntos.append(p)

    def get_puntos(self):
        return self._puntos

    def __str__(self):
        return f'{self._puntos}'

    def perimetro(self):
        if len(self._puntos) < 2:
            return 0
        sumatoria = 0
        for i in range(len(self._puntos) - 1):
            sumatoria += self._puntos[i].distancia(self._puntos[i + 1])
        sumatoria += self._puntos[-1].distancia(self._puntos[0])
        return sumatoria

poligono = Poligono()
poligono.insertarPunto(Punto2D(0, 0))
poligono.insertarPunto(Punto2D(2, 1))
poligono.insertarPunto(Punto2D(3, 3))
poligono.insertarPunto(Punto2D(1, 4))

print('Puntos:', poligono.get_puntos())
print('Perimetro:', poligono.perimetro())