
class Pila:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.elementos = []  
        self.tope = 0

    def insertar(self, elemento):
       
            self.elementos.append(elemento)
            self.tope += 1
            
    def eliminar(self):
        
        if self.tope > 0:
            self.tope -= 1
            return self.elementos.pop()
        else:
            print("Error: ya esta vacia , no hay nada.")
            return None

    def ver_estado(self):
        print(f"Contenido final de la pila: {self.elementos}")
        print(f"Número de elementos: {self.tope}")

mi_pila = Pila(8)
mi_pila.insertar('X')
mi_pila.insertar('Y')
mi_pila.eliminar()
mi_pila.eliminar()
mi_pila.eliminar()
mi_pila.insertar('V')
mi_pila.insertar('W')
mi_pila.eliminar()
mi_pila.insertar('R')
print(" RESULTADOS " )
mi_pila.ver_estado()

""" preguntas  1. ¿Con cuántos elementos quedó la pila? Con 2 elementos. 2.¿Hubo algún caso de error (desbordamiento o subdesbordamiento)?
si, ya que cuando se inetnta elimniar la pila u , esta falla ya que ya no hay mas pilas que elinminar."""

