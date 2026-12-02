from persona import Persona

personas = {
    1 : Persona('Lucia',40),
    2 : Persona('Sofia',50),
    3 : Persona('Marisa',50),
    4 : Persona('Camilo',80),
    5 : Persona('Esteban',90)}

print('listado de personas:')
for k in personas:
    print(personas[k].get_nombre(),', ',end='')
print()

def buscarPersona(k):
    if k in personas:
        #return(f'nombre: {personas[k].get_nombre}, {personas[k].get_peso}')
        p = personas[k]
        return p
    else:
        return None

dni = int(input('ingrese el dni de la persona que busca: '))
persona1 = buscarPersona(dni)
print(f'persona: {persona1.get_nombre()}, peso: {persona1.get_peso()}')

g = int(input('ingrese el nuevo peso de esa persona: '))
def modificarPeso(g,p):
    p.set_peso(g)
    return p
persona1 = modificarPeso(g,persona1)
print(f'persona: {persona1.get_nombre()}, nuevo peso: {persona1.get_peso()}')

    
    
