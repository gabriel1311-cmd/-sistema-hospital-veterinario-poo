#  Sistema de Gestión de Hospital Veterinario

Proyecto desarrollado en Python aplicando Programación Orientada a Objetos (POO).

## 👥 Integrantes
- Santiago Rodríguez Aguirre
- Jesús David Marulanda Vargas
- Richard Camilo Narváez Armero
- Gabriel Blanco

##  Descripción

Este sistema simula la gestión básica de un hospital veterinario, incluyendo:
- Registro de clientes
- Registro de mascotas
- Atención veterinaria
- Creación de consultas
- Generación de tratamientos
- Cálculo de costos
- Manejo de métodos de pago
  
## 🖼️ Ejecución del sistema

![Ejecución](ejecucion.png)

## Funcionalidades

- Se crea un cliente
- Se registran dos mascotas
- Un veterinario atiende una mascota
- Se genera una consulta
- Se agregan dos tratamientos
- Se calcula el costo total
- Se realiza el pago
- Se cambia el método de pago y se prueba nuevamente

## 🧱 Estructura del Proyecto
main.py
## 🧠 Conceptos de POO Aplicados

- **Encapsulamiento:** uso de atributos privados y métodos públicos
- **Abstracción:** clases que representan entidades reales
- **Herencia:** (si implementaste tipos de pago o tratamientos)
- **Polimorfismo:** diferentes comportamientos según el método de pago
- 
### Ejemplo aplicado

- La clase `Consulta` contiene múltiples `Tratamiento` (composición)
- Se usa polimorfismo en la clase `Pago` para permitir distintos métodos de pago
- Cada entidad (Cliente, Mascota, Veterinario) está modelada como una clase independiente

##  Ejecución >>

```bash
python main.py
