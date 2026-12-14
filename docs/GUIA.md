# Guía de uso y mantenimiento

## Organización

Los prefijos `01` a `05` indican una progresión de fundamentos hacia casos prácticos. Cada archivo es autónomo y se ejecuta directamente desde la terminal; no es necesario importarlo como módulo. Importar un ejercicio inicia sus solicitudes de entrada.

Se conservan los nombres, rutas, consignas y restricciones originales. `tests/` agrega pruebas externas, sin convertir los ejercicios introductorios en una arquitectura distinta de la enseñada.

## Datos y límites

- El sistema de turnos ofrece cuatro lugares el lunes y tres el martes; no persiste información.
- La ferretería mantiene nombres y cantidades en listas paralelas. Antes de dar de alta un producto adicional se debe cargar el stock inicial de las herramientas existentes.
- El cajero y el kiosco son simuladores educativos con montos ficticios.
- El bingo usa aleatoriedad: cada ejecución puede terminar en una cantidad diferente de sorteos.
- Las validaciones responden a las consignas. No se prometen validación exhaustiva de Unicode, manejo universal de EOF ni uso concurrente.
- Para cerrar de forma anticipada se puede utilizar Ctrl+C en la terminal.

## Captura real

`docs/screenshots/sistema-turnos.png` fue capturada el 14/12/2026 en xterm sobre Linux, ejecutando el programa con una pseudoterminal y entradas de demostración (`Ana`, reserva de `Pedro` el lunes, consulta de agenda, resumen y salida). Muestra el programa real; no es una maqueta. Los nombres son datos de prueba.

## Contribuciones

Ejecutar la suite antes de proponer cambios. Si una corrección altera una consigna, documentarla y conservar el estado académico anterior. No atribuir esta colección a otros autores sin evidencia del historial.
