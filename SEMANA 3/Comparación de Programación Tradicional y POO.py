# Programación Tradicional
# Promedio semanal del clima (valores predefinidos)
# -----------------------------------------------------------

def obtener_temperaturas():
    """
    Retorna una lista con las temperaturas de la semana.
    """
    temperaturas = [22, 24, 23, 25, 26, 27, 24]
    return temperaturas


def calcular_promedio(temps):
    """
    Calcula el promedio de una lista de temperaturas.
    """
    return sum(temps) / len(temps)


def main_tradicional():
    print("=== PROGRAMACIÓN TRADICIONAL ===")

    temperaturas = obtener_temperaturas()
    promedio = calcular_promedio(temperaturas)

    print("Temperaturas de la semana:", temperaturas)
    print(f"Promedio semanal: {promedio:.2f}°C")


# Ejecutar
main_tradicional()

print()
print()
# -----------------------------------------------------------
# Programación Orientada a Objetos (POO)
# Promedio semanal del clima (valores predefinidos)
# -----------------------------------------------------------

class ClimaSemanal:
    """
    Clase que maneja las temperaturas semanales.
    """

    def __init__(self):
        # Encapsulamiento: atributo privado
        self.__temperaturas = [22, 24, 23, 25, 26, 27, 24]

    def calcular_promedio(self):
        """
        Calcula el promedio semanal.
        """
        return sum(self.__temperaturas) / len(self.__temperaturas)

    def mostrar_datos(self):
        """
        Muestra las temperaturas y el promedio.
        """
        print("Temperaturas de la semana:", self.__temperaturas)
        print(f"Promedio semanal: {self.calcular_promedio():.2f}°C")


# Herencia
class ClimaExtendido(ClimaSemanal):
    def mensaje(self):
        print("Datos climáticos procesados correctamente.")


def main_poo():
    print("=== PROGRAMACIÓN ORIENTADA A OBJETOS (POO) ===")

    clima = ClimaExtendido()
    clima.mostrar_datos()
    clima.mensaje()


# Ejecutar
main_poo()
