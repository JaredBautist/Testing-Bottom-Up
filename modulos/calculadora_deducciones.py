# Calculadora de deducciones
class CalculadoraDeducciones:
    """Módulo base para cálculo de deducciones"""

    def calcular_seguro_medico(self, salario_base):
        """Calcula deducción de seguro médico"""
        return salario_base * 0.03  # 3%

    def calcular_pension(self, salario_base):
        """Calcula deducción de pensión"""
        return salario_base * 0.04  # 4%

    def calcular_otras_deducciones(self, salario_base):
        """Calcula otras deducciones menores"""
        return salario_base * 0.01  # 1%

    def calcular_total_deducciones(self, salario_base):
        """Calcula el total de deducciones"""
        seguro = self.calcular_seguro_medico(salario_base)
        pension = self.calcular_pension(salario_base)
        otras = self.calcular_otras_deducciones(salario_base)
        return seguro + pension + otras