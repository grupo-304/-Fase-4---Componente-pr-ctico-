from abc import ABC, abstractmethod
from datetime import datetime
import os

# ------------------ LOGGER ------------------
# Esta clase permite guardar en un archivo de texto
# todos los errores y eventos importantes del sistema.

class Logger:
    @staticmethod
    def registrar(mensaje):
        with open("logs.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()} - {mensaje}\n")



# ------------------ EXCEPCIONES PERSONALIZADAS ------------------
# Se crean excepciones personalizadas para manejar
# errores específicos relacionados con clientes,

class ClienteError(Exception):
    pass

class ServicioError(Exception):
    pass

class ReservaError(Exception):
    pass



# ------------------ CLASE ABSTRACTA ------------------
# Esta clase sirve como base para otras entidades del sistema.
# Obliga a las clases hijas a implementar el método mostrar().

class Entidad(ABC):
    def __init__(self, id):
        self._id = id

    @abstractmethod
    def mostrar(self):
        pass



# ------------------ CLIENTE ------------------
# Esta clase representa a los clientes del sistema.
# Incluye validación de correo electrónico mediante
# encapsulación usando propiedades.

class Cliente(Entidad):
    def __init__(self, id, nombre, email):
        super().__init__(id)
        self.nombre = nombre
        self.email = email

 # Muestra la información del cliente

    def mostrar(self):
        return f"Cliente: {self.nombre} - {self.email}"

 # Getter del atributo email

    @property
    def email(self):
        return self._email

 # Setter del email con validación

    @email.setter
    def email(self, valor):
        if "@" not in valor:
            raise ClienteError("Email inválido")
        self._email = valor



# ------------------ SERVICIO ABSTRACTO ------------------
# Clase base para todos los servicios del sistema.
# Define métodos obligatorios que las clases hijas
# deben implementar.

class Servicio(ABC):
    def __init__(self, nombre, costo_base):
        self.nombre = nombre
        self.costo_base = costo_base

 # Método abstracto para calcular costos

    @abstractmethod
    def calcular_costo(self, *args):
        pass

# Método abstracto para describir el servicio

    @abstractmethod
    def descripcion(self):
        pass



# ------------------ SERVICIOS DERIVADOS ------------------
# Cada clase representa un tipo de servicio diferente
# y aplica polimorfismo al sobrescribir métodos.


# Servicio de reserva de salas por horas
class ReservaSala(Servicio):
    def calcular_costo(self, horas=1):
        return self.costo_base * horas

    def descripcion(self):
        return "Reserva de sala por horas"


# Servicio de alquiler de equipos tecnológicos
class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias=1):
        return self.costo_base * dias

    def descripcion(self):
        return "Alquiler de equipos tecnológicos"


# Servicio de asesoría especializada
# Incluye descuentos opcionales en el cálculo del costo.
class Asesoria(Servicio):
    def calcular_costo(self, horas=1, descuento=0):
        costo = self.costo_base * horas
        return costo - (costo * descuento)

    def descripcion(self):
        return "Asesoría especializada"



# ------------------ RESERVA ------------------
# Esta clase administra las reservas realizadas
# por los clientes y controla su estado.

class Reserva:
    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

# Confirma la reserva validando la duración
# y manejando posibles errores.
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
        
# Cambia el estado de la reserva a cancelada
    def cancelar(self):
        self.estado = "Cancelada"

 # Procesa el pago calculando el costo del servicio
    # y controlando posibles errores durante el proceso.
    def procesar_pago(self):
        try:
            costo = self.servicio.calcular_costo(self.duracion)
            return costo
        except Exception as e:
            Logger.registrar(f"Error en pago: {e}")
            print("Error en pago:", e)
            return 0



# ------------------ SISTEMA ------------------
# Esta clase administra los clientes, servicios
# y reservas del sistema utilizando listas.

class Sistema:
    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

# Agrega un cliente al sistema
    # y registra errores si ocurren.
    def agregar_cliente(self, cliente):
        try:
            self.clientes.append(cliente)
            print("Cliente agregado:", cliente.nombre)
        except Exception as e:
            Logger.registrar(f"Error agregando cliente: {e}")
            print("Error agregando cliente:", e)

# Agrega un servicio disponible al sistem
    def agregar_servicio(self, servicio):
        try:
            self.servicios.append(servicio)
            print("Servicio agregado:", servicio.nombre)
        except Exception as e:
            Logger.registrar(f"Error agregando servicio: {e}")
            print("Error agregando servicio:", e)

 # Crea una nueva reserva y la confirma
    # antes de almacenarla en la lista.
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
# En este bloque se ejecuta todo el sistema:
# - Creación de clientes
# - Registro de servicios
# - Creación de reservas
# - Procesamiento de pagos

try:

# Se crea el sistema principal

    sistema = Sistema()

    # CLIENTES
     # Registro de un cliente válido

    c1 = Cliente(1, "Ana", "ana@email.com")
    sistema.agregar_cliente(c1)

   # Registro de un cliente inválido
    # para probar el manejo de excepciones
    try:
        c2 = Cliente(2, "Luis", "correo_invalido")
        sistema.agregar_cliente(c2)

    except Exception as e:
        Logger.registrar(f"Error cliente: {e}")
        print("Error cliente:", e)

    # SERVICIOS
     # Creación de diferentes servicios disponibles
    s1 = ReservaSala("Sala VIP", 50)
    s2 = AlquilerEquipo("Laptop", 30)
    s3 = Asesoria("Consultoría", 100)

    sistema.agregar_servicio(s1)
    sistema.agregar_servicio(s2)
    sistema.agregar_servicio(s3)

    # RESERVAS
     # Creación de reservas válidas
    r1 = sistema.crear_reserva(c1, s1, 2)
    r2 = sistema.crear_reserva(c1, s2, 3)

    # Reserva inválida para validar excepciones
    r3 = sistema.crear_reserva(c1, s3, -1)

    # PAGOS
    # Procesamiento de pagos de las reservas creadas
    if r1:
        print("Pago reserva 1:", r1.procesar_pago())

    if r2:
        print("Pago reserva 2:", r2.procesar_pago())

    if r3:
        print("Pago reserva 3:", r3.procesar_pago())

    print("\nPrograma finalizado correctamente.")

# Captura cualquier error general inesperado
except Exception as e:
    print("ERROR GENERAL:", e)

# PAUSA FINAL
# Mantiene abierta la consola al finalizar el programa
os.system("pause")