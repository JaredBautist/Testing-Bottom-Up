# Driver de prueba para testing bottom-up
class TestDriver:
    """Driver simple para facilitar las pruebas"""
    
    def __init__(self, calculadora):
        self.calculadora = calculadora
    
    def ejecutar_prueba(self, metodo, *args):
        """Ejecuta una prueba y devuelve el resultado"""
        try:
            resultado = getattr(self.calculadora, metodo)(*args)
            return {"exito": True, "resultado": resultado}
        except Exception as e:
            return {"exito": False, "error": str(e)}