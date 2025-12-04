from cuentacorrientemain import CuentaCorriente

def main():
    titular1 = CuentaCorriente("Juan Perez", 5000)
    titular2 = CuentaCorriente("María Gomez", 500)

    print("Estado inicial")
    print(titular1.consultar())
    print(titular2.consultar())
    print("-" * 40)

    print("Deposito")
    mensaje = titular1.depositar(250)
    print(mensaje)
    print(titular1.consultar())
    print("-" * 40)

    print("Retiro")
    mensaje = titular2.retirar(100)
    print(mensaje)
    print(titular2.consultar())
    print("-" * 40)
    
    print("Transferencia")
    mensaje = titular1.transferir_a(titular2, 300)
    print(mensaje)
    print(titular1.consultar())
    print(titular2.consultar())
    print("-" * 40)
    
    print("Bloqueo de cuenta")
    print(titular2.bloquear_cuenta())
    print(titular2.consultar())
    print("-" * 40)

    print("Intento de retiro en cuenta bloqueada")
    mensaje = titular2.retirar(50)
    print(mensaje)
    print("-" * 40)

    print("Reactivar cuenta")
    print(titular2.activar_cuenta())
    print(titular2.consultar())
    print("-" * 40)

    print("Nueva transferencia")
    mensaje = titular2.transferir_a(titular1, 100)
    print(mensaje)
    print(titular1.consultar())
    print(titular2.consultar())
    print("-" * 40)

if __name__ == "__main__":
    main()
