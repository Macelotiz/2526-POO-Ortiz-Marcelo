# Tecnicas fundamentales de la Programacion Orientada a Objetos (POO):
# abstraccion, encapsulacion, herencia y polimorfismo.

# ABSTRACCION
# La abstraccion consiste en mostrar solo lo esencial y ocultar los detalles complicados.
# Es como usar un telefono: solo presionas botones sin saber cómo funciona internamente.

class Cafetera:
    def __init__(self):
        self.agua = 100  # nivel de agua

    def preparar_cafe(self):
        if self.agua > 0:
            print("Preparando café...")
            self.agua -= 10
        else:
            print("No hay agua. Llena la cafetera.")

# Uso
c = Cafetera()
c.preparar_cafe()

# Explicacion
# El usuario solo usa preparar_cafe().
# No necesita saber cómo calienta el agua o cómo filtra el café.
# Es decir, se ocultan los detalles internos → abstraccion.


# ENCAPSULACION
# Consiste en proteger los datos para que no puedan ser modificados directamente desde afuera.

class CuentaBancaria:
    def __init__(self):
        self.__saldo = 0  # atributo privado

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad

    def consultar_saldo(self):
        return self.__saldo

# Uso
cuenta = CuentaBancaria()
cuenta.depositar(100)
print(cuenta.consultar_saldo())

# Explicacion
# _saldo está protegido (encapsulado).
# No se puede hacer: cuenta._saldo = 999.
# Solo se modifica mediante metodos seguros (depositar).


# HERENCIA
# La herencia permite que una clase “hija” tenga atributos y métodos de una clase “padre”.

class Animal:
    def hablar(self):
        print("El animal hace un sonido.")

class Perro(Animal):
    def hablar(self):
        print("El perro ladra: Guau guau")

# Uso
p = Perro()
p.hablar()

#Explicacion
# Perro hereda de Animal.
# La clase hija puede usar y también modificar (sobrescribir) métodos del padre.
# Perro.hablar() reemplaza el metodo original.


# POLIMORFISMO
# Significa que una misma función puede tener comportamientos distintos segun el objeto que la use.

class Gato:
    def hablar(self):
        print("El gato maúlla: Miau")

class Vaca:
    def hablar(self):
        print("La vaca muge: Muuu")

def hacer_hablar(animal):
    animal.hablar()  # mismo metodo, diferente comportamiento

# Uso
hacer_hablar(Gato())
hacer_hablar(Vaca())

# Explicacion
# Ambos objetos tienen un metodo hablar().
# Aunque se llama igual, cada clase lo ejecuta a su manera.
# Eso es polimorfismo: una misma interfaz, distintos comportamientos.