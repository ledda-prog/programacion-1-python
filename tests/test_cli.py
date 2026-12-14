"""Pruebas de comportamiento de los programas originales mediante stdin/stdout."""
from pathlib import Path
import os
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]

class CliTests(unittest.TestCase):
    def run_cli(self, path, inputs):
        result = subprocess.run([sys.executable, str(ROOT / path)], input=inputs,
                                capture_output=True, text=True, encoding="utf-8", timeout=10,
                                env={**os.environ, "PYTHONIOENCODING": "utf-8", "COLUMNS": "90"})
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout[-1500:])
        return result.stdout

    def test_cajero_deposito_retiro_y_saldo_insuficiente(self):
        out = self.run_cli("01-fundamentos/cajero.py", "2\n1000\n3\n100\n3\n999999\n1\n4\n")
        self.assertIn("50900", out)
        self.assertIn("NO PUEDES RETIRAR", out)

    def test_carrito_no_acepta_pago_insuficiente(self):
        out = self.run_cli("01-fundamentos/carrito_compras.py", "0\n1\n2\n3\n4\n100\n10000\n5\n")
        self.assertIn("Vuelto: $2000", out)
        self.assertIn("El efectivo no alcanza", out)

    def test_campus_bloquea_tras_tres_intentos(self):
        out = self.run_cli("02-validaciones/acceso_campus.py", "x\nx\nx\nx\nx\nx\n")
        self.assertIn("cuenta bloqueada", out)
        self.assertNotIn("acceso concedido", out)

    def test_campus_ingreso_y_cambio_de_clave(self):
        out = self.run_cli("02-validaciones/acceso_campus.py", "alumno\npython123\n1\n2\nx\nsegura123\nno\nsegura123\n4\n")
        self.assertIn("inscripto", out)
        self.assertIn("minimo 7 caracteres", out)
        self.assertIn("clave cambiada correctamente", out)

    def test_caja_descuentos_y_promedio(self):
        out = self.run_cli("02-validaciones/caja_kiosco.py", "Ana\n2\n100\ns\n200\nn\n")
        self.assertIn("$290.00", out)
        self.assertIn("$145.00", out)

    def test_asientos_duplicados_rango_y_resumen(self):
        out = self.run_cli("03-listas-y-matrices/gestion_asientos.py", "0\n1\n0\n1\n9\n9\n-1\n-1\n")
        self.assertIn("ya estaba ocupado", out)
        self.assertIn("fuera de rango", out)
        self.assertIn("Hay 1 asientos ocupados", out)

    def test_asientos_entrada_no_numerica(self):
        out = self.run_cli("03-listas-y-matrices/gestion_asientos.py", "abc\n-1\n-1\n")
        self.assertIn("número entero", out)
        self.assertIn("Hay 0 asientos ocupados", out)

    def test_bingo_finaliza_con_una_linea_completa(self):
        out = self.run_cli("03-listas-y-matrices/simulador_bingo.py", "")
        self.assertIn("¡BINGO!", out)
        count = int(out.rsplit("Números sorteados:", 1)[1].strip())
        self.assertTrue(5 <= count <= 50)
        lines = out.split("¡BINGO!")[0].strip().splitlines()[-5:]
        board = [line.split() for line in lines]
        self.assertTrue(all(len(row) == 5 for row in board))
        self.assertTrue(any(all(x == "X" for x in row) for row in board)
                        or any(all(board[r][c] == "X" for r in range(5)) for c in range(5))
                        or all(board[i][i] == "X" for i in range(5))
                        or all(board[i][4-i] == "X" for i in range(5)))

    def test_kiosco_listas_cierre_y_recaudacion(self):
        out = self.run_cli("03-listas-y-matrices/ejercicio_listas.py", "1\n1\nAlfajor\n100\n7\nalfajor\n3\n8\n9\n")
        self.assertIn("Recaudación total: $300", out)
        self.assertIn("Producto más vendido: Alfajor", out)

    def test_turnos_reserva_duplicada_cancelacion_y_resumen(self):
        out = self.run_cli("04-proyectos/sistema_turnos.py", "Ana\n1\n1\nPedro\n1\n1\nPedro\n2\n1\nPedro\n4\n5\n")
        self.assertIn("ya tiene un turno", out)
        self.assertIn("turno cancelado correctamente", out)
        self.assertIn("Turnos libres lunes:  4", out)

    def test_escape_victoria(self):
        out = self.run_cli("04-proyectos/escape_room.py", "Nacho\n1\n1\n2\n2\n")
        self.assertIn("GANASTE, PUDISTE ABRIR LA BOVEDA", out)

    def test_escape_bloqueo_por_forzar_tres_veces(self):
        out = self.run_cli("04-proyectos/escape_room.py", "Nacho\n1\n1\n1\n3\n3\n3\n")
        self.assertIn("ALARMA ACTIVADA POR FORZAR 3 VECES", out)
        self.assertIn("PERDISTE, LA ALARMA BLOQUEO", out)

    def test_gladiador_victoria_sin_represalia_final(self):
        out = self.run_cli("04-proyectos/simulador_gladiador.py", "Nacho\nno\n" + "1\n" * 7)
        self.assertIn("¡VICTORIA!", out)
        self.assertEqual(out.count(">Te acerto el golpe"), 6)

    def test_gladiador_derrota_sin_pociones(self):
        out = self.run_cli("04-proyectos/simulador_gladiador.py", "Nacho\nno\n" + "3\n" * 17)
        self.assertIn("No quedan mas pociones", out)
        self.assertIn("DERROTA", out)

    def test_ferreteria_stock_y_retiro_excesivo(self):
        out = self.run_cli("05-casos-practicos/control_stock_ferreteria.py", "1\n1\nMartillo\n2\n5\n7\nquitar\nMartillo\n6\n3\n8\n")
        self.assertIn("Stock insuficiente", out)
        self.assertIn("Herramienta: Martillo, Stock: 5", out)

    def test_ferreteria_no_desalinea_stock_sin_carga_inicial(self):
        out = self.run_cli("05-casos-practicos/control_stock_ferreteria.py", "1\n1\nMartillo\n6\n2\n5\n6\nSierra\n2\n3\n8\n")
        self.assertIn("Primero debe cargar el stock de todas las herramientas", out)
        self.assertIn("Herramienta: Martillo, Stock: 5", out)
        self.assertIn("Herramienta: Sierra, Stock: 2", out)

if __name__ == "__main__":
    unittest.main()
