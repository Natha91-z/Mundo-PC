from computadora import Computadora
from orden import Orden
from monitor import Monitor
from teclado import Teclado
from raton import Raton

print('Mundo PC')

monitor1 = Monitor('Dell', 24)
teclado1 = Teclado('Logitech', 'USB')
raton1 = Raton('HP', 'Bluetooth')

computadora1 = Computadora('PC-1', monitor1, teclado1, raton1)


monitor2 = Monitor('Acer', 27)
teclado2 = Teclado('Microsoft', 'Wireless')
raton2 = Raton('Logitech', 'USB')

computadora2 = Computadora('PC-2', monitor2, teclado2, raton2)


# Crear lista de computadoras

computadoras = [computadora1, computadora2]
orden1 = Orden(computadoras)


teclado3 = Teclado('Razer', 'USB')
raton3 = Raton('Razer', 'USB')
monitor3 = Monitor('Razer', 32)
computadora3 = Computadora('PC-3', monitor3, teclado3, raton3)
orden1.agregar_computadora(computadora3)
print(orden1)