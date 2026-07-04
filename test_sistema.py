# -*- coding: utf-8 -*-
import unittest
from codigo_sistema import SistemaVeloRaptors

class TestSistemaVeloRaptorsM3(unittest.TestCase):

    def setUp(self):
        """Inicializa el entorno poblando datos de prueba base."""
        self.sistema = SistemaVeloRaptors()
        # Registro base parametrizado con todos los campos exigidos en HU 2
        self.sistema.registrar_corredor(
            "miguel@veloraptors.cl", "pass1234", "Miguel Ángel", "González", "1991-03-15", 35,
            "DNI", "17427082-1", "Chilena", "Santiago", "Chile", "Masculino", "8320000",
            "+56912345678", "Juan González", "+56987654321"
        )
        # Carga inicial válida para HU 10
        self.sistema.cargar_carrera_desde_sistema(
            "C1", "Maratón de Santiago", "Santiago Central", "2026-10-12", "2223344",
            "informes@maraton.cl", "42k", 25000.00, "foto1.jpg", 101, "Kit Pro"
        )

    # --- TEST DE EDAD REFACTORIZADOS (HU 2) ---
    def test_registrar_corredor_edad_borde_inferior_valido(self):
        """Prueba valor límite: 18 años exactos (Válido)."""
        res = self.sistema.registrar_corredor(
            "atleta18@test.com", "pass123", "Atleta", "Borde", "2008-01-01", 18,
            "DNI", "9999", "Chilena", "Stgo", "Chile", "Masculino", "123", "123", "N", "123"
        )
        self.assertEqual(res, "Registro exitoso")

    def test_registrar_corredor_edad_borde_superior_valido(self):
        """Prueba valor límite: 79 años exactos (Válido)."""
        res = self.sistema.registrar_corredor(
            "atleta79@test.com", "pass123", "Atleta", "Senior", "1947-01-01", 79,
            "DNI", "9999", "Chilena", "Stgo", "Chile", "Masculino", "123", "123", "N", "123"
        )
        self.assertEqual(res, "Registro exitoso")

    def test_registrar_corredor_edad_invalida_menor(self):
        """Clase de equivalencia inválida: Menor de 18 años (Rechazo)."""
        res = self.sistema.registrar_corredor(
            "joven@test.com", "pass123", "Joven", "Atleta", "2012-01-01", 14,
            "DNI", "9999", "Chilena", "Stgo", "Chile", "Masculino", "123", "123", "N", "123"
        )
        self.assertEqual(res, "Edad fuera del rango permitido")

    def test_registrar_corredor_edad_invalida_mayor(self):
        """Clase de equivalencia inválida: 80 años exactos (Rechazo)."""
        res = self.sistema.registrar_corredor(
            "anciano@test.com", "pass123", "Anciano", "Atleta", "1946-01-01", 80,
            "DNI", "9999", "Chilena", "Stgo", "Chile", "Masculino", "123", "123", "N", "123"
        )
        self.assertEqual(res, "Edad fuera del rango permitido")

    # --- NUEVOS TEST DE VALIDACIÓN DE COSTO DE CARRERA (HU 10) ---
    def test_cargar_carrera_costo_valido(self):
        """Caso Feliz: Monto numérico intermedio válido."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C2", "Giro Nocturno", "Viña del Mar", "2026-11-05", "111222", "info@giro.cl",
            "10k", 5500.75, "giro.png", 202, "Kit Standard"
        )
        self.assertEqual(res, "Carrera cargada exitosamente")
        self.assertEqual(self.sistema.carreras["C2"].costo, 5500.75)

    def test_cargar_carrera_costo_nulo(self):
        """Clase Inválida: Costo es None (Nulo)."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_Null", "Carrera Invalida", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            None, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Costo no puede ser nulo")

    def test_cargar_carrera_costo_no_numerico(self):
        """Clase Inválida: Cadena de texto alfanumérica no convertible."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_Str", "Carrera Invalida", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            "Gratis_Promocion", "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Costo debe ser numérico con decimales")

    def test_cargar_carrera_costo_negativo(self):
        """Clase Inválida: Monto por debajo de cero."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_Neg", "Carrera Negativa", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            -150.00, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "No aceptará valores negativos")

    def test_cargar_carrera_costo_limite_inferior_invalido(self):
        """Valor Límite: Exactamente 1500.00 (Debe ser rechazado por ser menor o igual)."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_Low", "Carrera Barata", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            1500.00, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Monto fuera de los límites permitidos (1500 a 99999999)")

    def test_cargar_carrera_costo_limite_inferior_valido(self):
        """Valor Límite BVA: 1500.01 (Monto mínimo aceptado)."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_LowV", "Carrera Minima", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            1500.01, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Carrera cargada exitosamente")

    def test_cargar_carrera_costo_limite_superior_valido(self):
        """Valor Límite: 99999999.00 (Monto máximo absoluto aceptado)."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_MaxV", "Carrera Premium", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            99999999.00, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Carrera cargada exitosamente")

    def test_cargar_carrera_costo_limite_superior_invalido(self):
        """Valor Límite: 99999999.01 (Excede el límite superior)."""
        res = self.sistema.cargar_carrera_desde_sistema(
            "C_MaxI", "Carrera Costosa", "Lugar", "Fecha", "1", "m@m.cl", "5k",
            99999999.01, "img.jpg", 100, "Kit"
        )
        self.assertEqual(res, "Monto fuera de los límites permitidos (1500 a 99999999)")

if __name__ == '__main__':
    unittest.main()