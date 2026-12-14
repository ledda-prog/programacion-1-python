# Python Fundamentals & Projects

Ejercicios y aplicaciones de consola de **Programación 1 · UTN Mendoza**, por Ignacio Ledda.

Una colección de 11 programas para practicar validaciones, algoritmos, listas, matrices y gestión de estados. Los proyectos mantienen las restricciones de cada consigna académica; por eso algunos utilizan variables individuales en lugar de colecciones.

![Sistema de turnos ejecutado en una terminal real](docs/screenshots/sistema-turnos.png)

## Empezar

Requisito: **Python 3.10 o posterior** (se utiliza `match`). Sin dependencias externas.

```bash
git clone https://github.com/ledda-prog/programacion-1-python.git
cd programacion-1-python
python 04-proyectos/sistema_turnos.py
```

En Linux puede ser necesario usar `python3`; en Windows también se puede usar `py`. Ejecutá un archivo a la vez: son programas interactivos independientes. Los datos viven en memoria y se reinician al cerrar.

## Proyectos para explorar

| Programa | Qué permite hacer | Conceptos |
| --- | --- | --- |
| [Sistema de turnos](04-proyectos/sistema_turnos.py) | Reservar, cancelar y consultar agendas de lunes y martes | Validación, estados, control de duplicados |
| [Control de stock](05-casos-practicos/control_stock_ferreteria.py) | Cargar herramientas, consultar existencias, agregar y retirar stock | Listas paralelas, invariantes, búsquedas |
| [Escape Room](04-proyectos/escape_room.py) | Abrir una bóveda con energía, tiempo y alarma | Bucles, reglas de juego, condiciones de fin |
| [Gladiador](04-proyectos/simulador_gladiador.py) | Combate por turnos con ataques y pociones | Menús, acumuladores, victoria y derrota |

## Catálogo completo

| Carpeta | Archivos |
| --- | --- |
| `01-fundamentos/` | `cajero.py`, `carrito_compras.py` |
| `02-validaciones/` | `acceso_campus.py`, `caja_kiosco.py` |
| `03-listas-y-matrices/` | `gestion_asientos.py`, `simulador_bingo.py`, `ejercicio_listas.py` (gestión de ventas de kiosco) |
| `04-proyectos/` | `sistema_turnos.py`, `escape_room.py`, `simulador_gladiador.py` |
| `05-casos-practicos/` | `control_stock_ferreteria.py` |
| `tests/` | Pruebas de los programas con entradas y salidas reales |
| `docs/` | Guía de ejecución, validación y capturas |

El nombre académico `ejercicio_listas.py` se conserva. Su función está aclarada en este catálogo para evitar romper referencias previas.

## Ejemplos

- Turnos: operador `Ana` → reservar (`1`) → lunes (`1`) → paciente `Pedro` → ver agenda (`3`).
- Ferretería: cargar herramientas (`1`) → cargar stock inicial (`2`) → actualizar (`7`).
- Campus: credenciales **ficticias de la consigna** `alumno` / `python123`. Es un ejercicio de validación en memoria, no un sistema real de autenticación.
- Asientos: filas `0–2`, columnas `0–3`, `-1` para salir.

## Verificar

```bash
python -m unittest discover -s tests -v
python -m compileall -q 01-fundamentos 02-validaciones 03-listas-y-matrices 04-proyectos 05-casos-practicos tests
```

Las 16 pruebas ejecutan los 11 programas en subprocesos con tiempo límite y comprueban resultados: saldos, vuelto, descuentos, bloqueo de acceso, ocupación de asientos, bingo, recaudación, reservas, combate, alarma y stock. GitHub Actions las ejecuta en Linux y Windows con Python 3.10 y 3.12.

## Origen y alcance

Repositorio académico de Ignacio Ledda, UTN Mendoza. La rama [archivo-academico-2026-12-14](../../tree/archivo-academico-2026-12-14) conserva íntegro el estado anterior a esta revisión. No se reescribió el historial.

Las mejoras posteriores corrigen dos fallos comprobados: una entrada no numérica en asientos y un alta de herramienta sin stock inicial. Las consignas y comentarios originales permanecen en los archivos.

[Guía y limitaciones](docs/GUIA.md) · [Registro de cambios](CHANGELOG.md) · [Validación](docs/VALIDACION.md)
