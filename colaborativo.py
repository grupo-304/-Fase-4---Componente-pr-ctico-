from abc import ABC, abstractmethod
from datetime import datetime
import os

# ------------------ LOGGER ------------------
class Logger:
    @staticmethod
    def registrar(mensaje):
        with open("logs.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()} - {mensaje}\n")


# ------------------ EXCEPCIONES PERSONALIZADAS ------------------
class ClienteError(Exception):
    pass

class ServicioError(Exception):
    pass

class ReservaError(Exception):
    pass


# ------------------ CLASE ABSTRACTA ------------------
class Entidad(ABC):
    def __init__(self, id):
        self._id = id

    @abstractmethod
    def mostrar(self):
        pass


# ------------------ CLIENTE ------------------
class Cliente(Entidad):
    def __init__(self, id, nombre, email):
        super().__init__(id)
        self.nombre = nombre
        self.email = email

    def mostrar(self):
        return f"Cliente: {self.nombre} - {self.email}"

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if "@" not in valor:
            raise ClienteError("Email inválido")
        self._email = valor


# ------------------ SERVICIO ABSTRACTO ------------------
class Servicio(ABC):
    def __init__(self, nombre, costo_base):
        self.nombre = nombre
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, *args):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# ------------------ SERVICIOS DERIVADOS ------------------
class ReservaSala(Servicio):
    def calcular_costo(self, horas=1):
        return self.costo_base * horas

    def descripcion(self):
        return "Reserva de sala por horas"


class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias=1):
        return self.costo_base * dias

    def descripcion(self):
        return "Alquiler de equipos tecnológicos"


class Asesoria(Servicio):
    def calcular_costo(self, horas=1, descuento=0):
        costo = self.costo_base * horas
        return costo - (costo * descuento)

    def descripcion(self):
        return "Asesoría especializada"


# ------------------ RESERVA ------------------
class Reserva:
    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        try:
            if self.duracion <= 0:
                raise ReservaError("Duración inválida")

            self.estado = "Confirmada"
            return True

        except Exception as e:
            Logger.registrar(f"Error al confirmar reserva: {e}")
            print("Error al confirmar reserva:", e)
            return False

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar_pago(self):
        try:
            costo = self.servicio.calcular_costo(self.duracion)
            return costo
        except Exception as e:
            Logger.registrar(f"Error en pago: {e}")
            print("Error en pago:", e)
            return 0


# ------------------ SISTEMA ------------------
class Sistema:
    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def agregar_cliente(self, cliente):
        try:
            self.clientes.append(cliente)
            print("Cliente agregado:", cliente.nombre)
        except Exception as e:
            Logger.registrar(f"Error agregando cliente: {e}")
            print("Error agregando cliente:", e)

    def agregar_servicio(self, servicio):
        try:
            self.servicios.append(servicio)
            print("Servicio agregado:", servicio.nombre)
        except Exception as e:
            Logger.registrar(f"Error agregando servicio: {e}")
            print("Error agregando servicio:", e)

    def crear_reserva(self, cliente, servicio, duracion):
        try:
            reserva = Reserva(cliente, servicio, duracion)

            if reserva.confirmar():
                self.reservas.append(reserva)
                print("Reserva creada correctamente")
                return reserva

        except Exception as e:
            Logger.registrar(f"Error creando reserva: {e}")
            print("Error creando reserva:", e)


# ------------------ PROGRAMA PRINCIPAL ------------------

try:

    sistema = Sistema()

    # CLIENTES
    c1 = Cliente(1, "Ana", "ana@email.com")
    sistema.agregar_cliente(c1)

    # Cliente inválido
    try:
        c2 = Cliente(2, "Luis", "correo_invalido")
        sistema.agregar_cliente(c2)

    except Exception as e:
        Logger.registrar(f"Error cliente: {e}")
        print("Error cliente:", e)

    # SERVICIOS
    s1 = ReservaSala("Sala VIP", 50)
    s2 = AlquilerEquipo("Laptop", 30)
    s3 = Asesoria("Consultoría", 100)

    sistema.agregar_servicio(s1)
    sistema.agregar_servicio(s2)
    sistema.agregar_servicio(s3)

    # RESERVAS
    r1 = sistema.crear_reserva(c1, s1, 2)
    r2 = sistema.crear_reserva(c1, s2, 3)

    # Reserva inválida
    r3 = sistema.crear_reserva(c1, s3, -1)

    # PAGOS
    if r1:
        print("Pago reserva 1:", r1.procesar_pago())

    if r2:
        print("Pago reserva 2:", r2.procesar_pago())

    if r3:
        print("Pago reserva 3:", r3.procesar_pago())

    print("\nPrograma finalizado correctamente.")

except Exception as e:
    print("ERROR GENERAL:", e)

# PAUSA FINAL
os.system("pause")