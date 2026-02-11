class Computadora:
    contador_computadoras = 0

    def __init__(self,nombre,monitor,teclado,raton):
        self._id_computadora = Computadora.contador_computadoras + 1
        self._nombre = nombre
        self._monitor = monitor
        self._teclado = teclado
        self._raton = raton
        Computadora.contador_computadoras += 1

    def __str__(self):
        return f'Computadora: {self._id_computadora}, {self._nombre}\n{self._monitor}\n{self._teclado}\n{self._raton}'

# Codigo principal

if __name__ == '__main__':
    from monitor import Monitor
    from teclado import Teclado
    from raton import Raton

    monitor1 = Monitor('Dell', 24)
    teclado1 = Teclado('Logitech', 'USB')
    raton1 = Raton('HP', 'Bluetooth')

    computadora1 = Computadora('PC-1', monitor1, teclado1, raton1)
    print(computadora1)

    monitor2 = Monitor('Acer', 27)
    teclado2 = Teclado('Microsoft', 'Wireless')
    raton2 = Raton('Logitech', 'USB')

    computadora2 = Computadora('PC-2', monitor2, teclado2, raton2)
    print(computadora2)    