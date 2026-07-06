# Python OOP Architecture: Taller Mecánico "Segovia-Motor" 🛠️🐍

Sistema de gestión para taller mecánico diseñado bajo estrictos principios de Programación Orientada a Objetos (POO) y modelado de relaciones de software.

## 🏗️ Principios de Diseño Aplicados

* **Jerarquía de Clases:** Uso de clases abstractas (`ABC`) para definir contratos obligatorios, permitiendo una jerarquía clara entre tipos de empleados y clientes.
* **Relaciones de Software:**
    * **Composición:** Implementada en `Orden` y `Tarea`. La vida de las tareas está ligada a la orden; si la orden desaparece, las tareas carecen de sentido y se eliminan del sistema.
    * **Agregación:** Implementada en `Equipo` y `Mecánico`. Los mecánicos forman parte de un equipo, pero su existencia es independiente del mismo (si el equipo se disuelve, el mecánico sigue en la empresa).
    * **Asociación:** Implementada en `Mecánico` y `Cliente`. Relación temporal donde el mecánico interactúa con el cliente solo durante el aviso de entrega.
* **Encapsulamiento y Tipado:** Uso de *type hinting* (`pnombre: str`, `pdni: str`) para mejorar la legibilidad y mantenibilidad del código.

## 🚀 Competencias Técnicas
* **Manejo de Paquetes:** Estructuración de lógica mediante módulos independientes importados mediante `from x import y`.
* **Programación Defensiva:** Validación de estados y relaciones de objetos para asegurar que el sistema solo permita estados coherentes con el negocio.
