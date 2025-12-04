import random

class CuentaCorriente:
    def __init__(self, nombre_titular: str, saldo_inicial: float):
        if not isinstance(nombre_titular, str): # isinstance garantiza que el usuario no ingrese otro tipo de dato
            raise TypeError("El nombre del titular debe ser texto.") #typeerror es un tipo de error controlado cuando intentas usar un tipo de dato incorrecto 
        if not isinstance(saldo_inicial, (int, float)) or saldo_inicial < 0:
            raise ValueError("El saldo inicial debe ser un número positivo.") # valueerror se lanza cuuando es del tipo correcto pero su contenido no es valido 

        self.nombre_titular = nombre_titular
        self._saldo = float(saldo_inicial)
        self.numero_cuenta = self._generar_numero_cuenta()
        self.activa = True
        
    @property #con property protegemos y definimos reglas para por ejemplo cambiar el valor de saldo 
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, nuevo_saldo: float):
        if not isinstance(nuevo_saldo, (int, float)) or nuevo_saldo < 0:
            raise ValueError("El saldo debe ser un número positivo.")
        self._saldo = round(float(nuevo_saldo), 2)

    def depositar(self, monto: float) -> str:
        if not self.activa:
            return "La cuenta está bloqueada."
        if monto <= 0:
            return "El monto debe ser positivo."
        self._saldo += monto
        return f"Depósito exitoso. Saldo actual: ${self._saldo}"    

    def retirar(self, monto: float) -> str:
        if not self.activa:
            return "La cuenta está bloqueada."
        if monto <= 0:
            return "El monto debe ser positivo."
        if monto > self._saldo:
            return "Fondos insuficientes."
        self._saldo -= monto
        return f"Retiro exitoso. Saldo actual: ${self._saldo}"

    def transferir_a(self, otra_cuenta: "CuentaCorriente", monto: float) -> str:
        if not isinstance(otra_cuenta, CuentaCorriente):
            return "Cuenta destino inválida."
        if otra_cuenta is self:
            return "No puede transferirse dinero a sí mismo."
        if monto <= 0:
            return "El monto debe ser positivo."
        if monto > self._saldo:
            return "Fondos insuficientes."
        if not self.activa or not otra_cuenta.activa:
            return "Una de las cuentas está bloqueada."

        self._saldo -= monto
        otra_cuenta._saldo += monto
        return f"Transferencia de ${monto} a {otra_cuenta.nombre_titular} realizada con éxito."


    def bloquear_cuenta(self) -> str:
        self.activa = True
        return f"La cuenta {self.numero_cuenta} ha sido bloqueada."

    def activar_cuenta(self) -> str:
        self.activa = True
        return f"La cuenta {self.numero_cuenta} ha sido activada."


    def consultar(self) -> str:
        estado = "activa" if self.activa else "Bloqueada"
        return (f"Titular: {self.nombre_titular}\n"
                f"Número de cuenta: {self.numero_cuenta}\n"
                f"Saldo: ${self._saldo}\n"
                f"Estado: {estado}")

    def _generar_numero_cuenta(self) -> int:
        return abs(random.randint(10000000, 99999999))

    def __str__(self) -> str:
        return f"{self.nombre_titular} - {self.numero_cuenta} - ${self._saldo}"