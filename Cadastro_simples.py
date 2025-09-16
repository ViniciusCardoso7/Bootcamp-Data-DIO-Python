# Cadastro bancário simples

def cadastrar_cliente():
    cliente = {}
    cliente['nome'] = input("Nome completo: ")
    cliente['cpf'] = input("CPF: ")
    cliente['email'] = input("E-mail: ")
    cliente['saldo'] = float(input("Saldo inicial: R$ "))
    return cliente

def mostrar_cliente(cliente):
    print("\n--- Dados do Cliente ---")
    print(f"Nome: {cliente['nome']}")
    print(f"CPF: {cliente['cpf']}")
    print(f"E-mail: {cliente['email']}")
    print(f"Saldo: R$ {cliente['saldo']:.2f}")

def main():
    print("Cadastro Bancário Simples")
    clientes = []
    while True:
        cliente = cadastrar_cliente()
        clientes.append(cliente)
        mostrar_cliente(cliente)
        continuar = input("\nCadastrar outro cliente? (s/n): ").lower()
        if continuar != 's':
            break
    print("\nCadastro finalizado. Clientes cadastrados:")
    for idx, cliente in enumerate(clientes, 1):
        print(f"\nCliente {idx}:")
        mostrar_cliente(cliente)

if __name__ == "__main__":
    main()