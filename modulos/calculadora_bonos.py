# Calculadora de bonos
class CalculadoraBonos:
    """Módulo base para cálculo de bonos"""

    def calcular_bono_desempeno(self, salario_base, porcentaje_desempeno):
        """Calcula bono por desempeño"""
        if porcentaje_desempeno >= 90:
            return salario_base * 0.15  # 15% para excelente
        elif porcentaje_desempeno >= 80:
            return salario_base * 0.10  # 10% para bueno
        elif porcentaje_desempeno >= 70:
            return salario_base * 0.05  # 5% para regular
        else:
            return 0  # Sin bono

    def calcular_aguinaldo(self, salario_base):
        """Calcula aguinaldo anual"""
        return salario_base * 1.0  # Equivale a 1 mes de salario

    def calcular_vacaciones(self, salario_base, dias_vacaciones):
        """Calcula pago de vacaciones"""
        salario_diario = salario_base / 30
        return salario_diario * dias_vacaciones

    def calcular_total_bonos(self, salario_base, porcentaje_desempeno, dias_vacaciones):
        """Calcula el total de bonos"""
        bono_desempeno = self.calcular_bono_desempeno(salario_base, porcentaje_desempeno)
        vacaciones = self.calcular_vacaciones(salario_base, dias_vacaciones)
        return bono_desempeno + vacaciones