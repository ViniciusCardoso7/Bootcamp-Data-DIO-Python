saldo = 1000.0  # Saldo inicial

print("Bem-vindo ao banco!")
print(f"Seu saldo atual é: R$ {saldo:.2f}")

valor_saque = float(input("Digite o valor do saque: R$ "))

if valor_saque <= 0:
    print("Valor inválido para saque.")
elif valor_saque > saldo:
    print("Saldo insuficiente.")
else:
    saldo -= valor_saque
    print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")