from abc import ABC, abstractmethod

class Persona(ABC):
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    @abstractmethod
    def mostrar_cliente(self): pass 
# Herencia: Veterinario es una Persona con especialidad
class Veterinario(Persona):
    def __init__(self, nombre, documento, especialidad):
        super().__init__(nombre, documento)
        self.especialidad = especialidad

    def mostrar_cliente(self):
        return f"{self.nombre} - Veterinario en {self.especialidad}"

    def atender_mascota(self, mascota):
        return f"{self.nombre} atiende a {mascota.nombre}"

# Herencia: Recepcionista es una Persona simple
class Recepcionista(Persona):
    def mostrar_cliente(self):
        return f"{self.nombre} - Recepcionista"

# Herencia
class Cliente(Persona):
    def __init__(self, nombre, documento, telefono):
        super().__init__(nombre, documento)
        self.telefono = telefono
        self.mascotas = []  # Agregación: 

    def mostrar_cliente(self):
        return f"{self.nombre} - Cliente"

    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)

# Entidad independiente
class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso

# Composición
class Tratamiento:
    def __init__(self, nombre, costo, duracion_dias):
        self.nombre = nombre
        self.costo = costo
        self.duracion_dias = duracion_dias

# Asocia Veterinario y Mascota; CREA sus propios Tratamientos (composición)
class Consulta:
    COSTO_BASE = 50000

    def __init__(self, mascota, veterinario, motivo):
        self.mascota = mascota
        self.veterinario = veterinario
        self.motivo = motivo
        self.tratamientos = []  # Composición: los tratamientos nacen aquí

    def crear_tratamiento(self, nombre, costo, duracion):
        self.tratamientos.append(Tratamiento(nombre, costo, duracion))

    def calcular_costo_consulta(self):
        return self.COSTO_BASE + sum(t.costo for t in self.tratamientos)

# Clase abstracta base para métodos de pago (polimorfismo)
class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto): pass

# Polimorfismo
class PagoEfectivo(MetodoPago):
    def procesar_pago(self, monto): print(f"Pago en efectivo:      ${monto:,.0f}")

class PagoTarjeta(MetodoPago):
    def procesar_pago(self, monto): print(f"Pago con tarjeta:      ${monto:,.0f}")

class PagoTransferencia(MetodoPago):
    def procesar_pago(self, monto): print(f"Pago por transferencia: ${monto:,.0f}")

# Factura usa cualquier MetodoPago con polimorfismo
class Factura:
    IVA = 0.19

    def __init__(self, consulta):
        self.subtotal = consulta.calcular_costo_consulta()
        self.impuesto = self.subtotal * self.IVA
        self.total    = self.subtotal + self.impuesto

    def pagar(self, metodo_pago):  # Recibe cualquier subclase de MetodoPago
        print(f"\nSubtotal: ${self.subtotal:,.0f} | IVA: ${self.impuesto:,.0f} | Total: ${self.total:,.0f}")
        metodo_pago.procesar_pago(self.total)

#eexec
if __name__ == "__main__":
    vet     = Veterinario("Pablo", "123", "Cirugía")
    cliente = Cliente("Ana", "456", "300")
    mascota = Mascota("Firulais", "Perro", 5, 20)

    # 🔹 NUEVO: segunda mascota
    mascota2 = Mascota("Michi", "Gato", 3, 5)

    cliente.agregar_mascota(mascota)
    cliente.agregar_mascota(mascota2)

    # 🔹 NUEVO: uso del veterinario
    print(vet.atender_mascota(mascota))

    consulta = Consulta(mascota, vet, "Dolor abdominal")
    consulta.crear_tratamiento("Suero", 15000, 1)

    # 🔹 NUEVO: segundo tratamiento
    consulta.crear_tratamiento("Medicamento", 20000, 3)

    # 🔹 NUEVO: una sola factura para cambiar método de pago
    factura = Factura(consulta)

    factura.pagar(PagoTarjeta())

    print("\nCambiando método de pago...\n")

    factura.pagar(PagoEfectivo())
