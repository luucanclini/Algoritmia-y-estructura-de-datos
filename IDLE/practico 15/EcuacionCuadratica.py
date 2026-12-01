from math import sqrt

class EcuacionCuadratica:
    def __init__(self,a,b,c):

        if a == 0:
            raise Exception('para ser una ecuacion cuadratica A debe ser distinto de 0')
        
        self._a = a
        self._b = b
        self._c = c

    def __str__(self):
        return f'({self._a})x^2+({self._b})x+({self._c})'
    def __repr__(self):
        return f'EcuacionCuadratica(a = {self._a}, b = {self._b}, c = {self._c})'

    def discriminante(self):
        return (((self._b)**2)-4*self._a*self._c)

    def resolver(self):
        d = self.discriminante()
        if d < 0:
            raices = None
        else:
            x1 = (-(self._b) + sqrt(d))/(2*self._a)
            x2 = (-(self._b) - sqrt(d))/(2*self._a)
            raices = (x1,x2)
        return raices


try:
    ec = EcuacionCuadratica(5, 7, 1)
    print("La ecuacion es: ", ec)
    solucion = ec.resolver()
    print("Solucion: ", solucion)
except Exception as error:
    print('error: ', error)
