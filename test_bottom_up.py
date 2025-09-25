# Pruebas progresivas bottom-up
import pytest
from modulos.calculadora_impuestos import CalculadoraImpuestos
from modulos.calculadora_deducciones import CalculadoraDeducciones
from modulos.calculadora_bonos import CalculadoraBonos
from drivers.test_driver import TestDriver

class TestNivelBase:
    """Nivel 1: Prueba módulos atómicos"""

    def setup_method(self):
        self.calc = CalculadoraImpuestos()
        self.driver = TestDriver(self.calc)

    def test_isr_salario_bajo(self):
        # ARRANGE
        salario = 8000
        # ACT
        resultado = self.calc.calcular_isr(salario)
        # ASSERT
        assert resultado == 400  # 5% de 8000

    def test_isr_salario_medio(self):
        resultado = self.calc.calcular_isr(15000)
        assert resultado == 1500  # 10% de 15000

    def test_seguro_social(self):
        resultado = self.calc.calcular_seguro_social(10000)
        assert resultado == 625  # 6.25% de 10000


class TestNivelDeducciones:
    """Nivel 1b: Prueba módulo de deducciones"""
    
    def setup_method(self):
        self.calc_deducciones = CalculadoraDeducciones()
    
    def test_seguro_medico(self):
        resultado = self.calc_deducciones.calcular_seguro_medico(10000)
        assert resultado == 300  # 3% de 10000
    
    def test_pension(self):
        resultado = self.calc_deducciones.calcular_pension(10000)
        assert resultado == 400  # 4% de 10000
    
    def test_total_deducciones(self):
        resultado = self.calc_deducciones.calcular_total_deducciones(10000)
        assert resultado == 800  # 8% total


class TestNivelBonos:
    """Nivel 1c: Prueba módulo de bonos"""
    
    def setup_method(self):
        self.calc_bonos = CalculadoraBonos()
    
    def test_bono_excelente(self):
        resultado = self.calc_bonos.calcular_bono_desempeno(10000, 95)
        assert resultado == 1500  # 15% para 95%
    
    def test_bono_bueno(self):
        resultado = self.calc_bonos.calcular_bono_desempeno(10000, 85)
        assert resultado == 1000  # 10% para 85%
    
    def test_aguinaldo(self):
        resultado = self.calc_bonos.calcular_aguinaldo(10000)
        assert resultado == 10000  # 1 mes completo


class TestIntegracion:
    """Nivel 2: Prueba integración de módulos"""
    
    def setup_method(self):
        self.calc_impuestos = CalculadoraImpuestos()
        self.calc_deducciones = CalculadoraDeducciones()
        self.calc_bonos = CalculadoraBonos()
        self.driver = TestDriver(self.calc_impuestos)
    
    def test_calculo_completo_nomina(self):
        # ARRANGE
        salario_base = 10000
        # ACT
        isr = self.calc_impuestos.calcular_isr(salario_base)
        seguro = self.calc_impuestos.calcular_seguro_social(salario_base)
        deducciones = self.calc_deducciones.calcular_total_deducciones(salario_base)
        bonos = self.calc_bonos.calcular_bono_desempeno(salario_base, 85)
        
        total_deducciones = isr + seguro + deducciones
        salario_bruto = salario_base + bonos
        salario_neto = salario_bruto - total_deducciones
        # ASSERT
        assert salario_neto > 0
        assert total_deducciones < salario_bruto
    
    def test_integracion_basica(self):
        # Prueba simple de integración
        salario = 8000
        resultado = self.calc_impuestos.calcular_isr(salario)
        assert resultado == 400