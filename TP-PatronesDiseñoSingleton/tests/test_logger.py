"""Tests unitarios para src.model.logger (Singleton)."""

import unittest

from src.model.logger import Logger


class TestLogger(unittest.TestCase):
    def setUp(self):
        # El Logger es único para toda la ejecución (también entre tests),
        # así que se vacía antes de cada test.
        Logger().limpiar()

    def test_dos_llamadas_devuelven_la_misma_instancia(self):
        self.assertIs(Logger(), Logger())

    def test_log_agrega_el_prefijo_info(self):
        Logger().log("Consulta de saldo realizada")
        self.assertEqual(Logger().registros, ["[INFO] Consulta de saldo realizada"])

    def test_crear_otro_logger_no_borra_los_registros_anteriores(self):
        Logger().log("primer evento")
        Logger()  # Si el Singleton estuviera mal hecho, esto vaciaría la lista
        self.assertEqual(Logger().registros, ["[INFO] primer evento"])

    def test_los_registros_quedan_en_orden(self):
        logger = Logger()
        logger.log("uno")
        logger.log("dos")
        self.assertEqual(logger.registros, ["[INFO] uno", "[INFO] dos"])

    def test_registros_devuelve_una_copia(self):
        Logger().log("evento")
        Logger().registros.append("modificado desde afuera")
        self.assertEqual(Logger().registros, ["[INFO] evento"])


if __name__ == "__main__":
    unittest.main()
