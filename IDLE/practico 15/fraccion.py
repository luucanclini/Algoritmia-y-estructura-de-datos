import math 

class Fraccion:
    def __init__(self,numerador,denominador):

        if denominador == 0:
            raise ZeroDivisionError('el denominador no puede ser cero')
        
        self._numerador = numerador
        self._denominador = denominador

    def get_numerador(self):
        return self._numerador
    def get_denominador(self):
        return self._denominador

    def __str__(self):
        return f'{self._numerador}/{self._denominador}'
    def __repr__(self):
        return f'Fraccion(numerador={self._numerador}, denominador={self._denominador})'

    def get_numero(self):
        return self._numerador/self._denominador
    def suma(self,other):
        nuevo_numerador = (self._numerador*other._denominador)+(self._denominador*other._numerador)
        nuevo_denominador = self._denominador*other._denominador
        d = math.gcd(nuevo_numerador,nuevo_denominador)
        
        return Fraccion((nuevo_numerador//d),(nuevo_denominador//d))

    def producto(self,other):
        new_numerador = self._numerador * other._numerador
        new_denominador = self._denominador * other._denominador
        d = math.gcd(new_numerador,new_denominador)

        return Fraccion((new_numerador//d),(new_denominador//d))
    
    def division(self,other):
        new_numerador = self._numerador * other._denominador
        new_denominador = self._denominador * other._numerador
        d = math.gcd(new_numerador,new_denominador)

        return Fraccion((new_numerador//d),(new_denominador//d))

try:
    f1 = Fraccion(1,2)
    f2 = Fraccion(3,4)

    f3 = f1.suma(f2)
    print('f3: ', f3)

    print('getter: ',f1.get_numero())
    print('producto: ', f1.producto(f2))
    print('division: ',f1.division(f2))
except Exception as error:
    print('error: ', error)


        
