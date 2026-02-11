class Orden:
    contador_ordenes = 0

    def __init__(self,computadora):
        Orden.contador_ordenes += 1
        self._id_orden = Orden.contador_ordenes
        self._computadora = computadora
        
    def agregar_computadora(self,computadora):
        self._computadora = computadora

    def __str__(self):
        computadoras_str = ''
        for computadora in self._computadora:
            computadoras_str += '\n' + computadora.__str__()
        return f"Orden: {self._id_orden} Computadora: {self._computadora}"