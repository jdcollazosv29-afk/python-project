from cliente import Cliente
from servicio import ReservaSala
from reserva import Reserva

try:

    cliente1 = Cliente("Julian", "julian@gmail.com")

    servicio1 = ReservaSala("Sala VIP", 100)

    reserva1 = Reserva(cliente1, servicio1, 3)

    reserva1.confirmar()

    print(cliente1.mostrar_datos())
    print("Costo:", servicio1.calcular_costo())
    print("Estado:", reserva1.estado)

except Exception as e:

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")

    print("Error detectado:", e)