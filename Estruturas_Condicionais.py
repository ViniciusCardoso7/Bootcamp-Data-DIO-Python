# Exemplo de estrutura condicional simples
MAIOR_IDADE = 18

idade = int(input("Digite sua idade: "))

if idade >= MAIOR_IDADE:
    print("Você é maior de idade.Pode tirar a CNH!.")  
else:
    print("Você é menor de idade.Não pode tirar a CNH!.")

# Exemplo de estrutura condicional composta
MAIOR_IDADE = 18

idade = int(input("Digite sua idade: "))

if idade >= MAIOR_IDADE:
    print("Você é maior de idade.Pode tirar a CNH!.") 
elif idade < 0:
    print("Idade inválida.")    
elif idade < MAIOR_IDADE:
    print("Você é menor de idade.Não pode tirar a CNH!.")

# Exemplo de estrutura condicional encadeada

saldo = 1000.0  # Saldo inicial

print("Bem-vindo ao banco!")
print(f"Seu saldo atual é: R$ {saldo:.2f}")
valor_saque = float(input("Digite o valor do saque: R$ "))
if valor_saque <= 0:
    print("Valor inválido para saque.") 
    if valor_saque > saldo:
        print("Saldo insuficiente.")    
    else:
        saldo -= valor_saque
        print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")   
elif valor_saque > saldo:
    print("Saldo insuficiente.")
elif valor_saque > 0:
    saldo -= valor_saque
    print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")   
else:
    print("Operação inválida.") 

#Exemplo de estrutura Condicional Aninhada
saldo = 1000.0  # Saldo inicial
print("Bem-vindo ao banco!")
print(f"Seu saldo atual é: R$ {saldo:.2f}")
valor_saque = float(input("Digite o valor do saque: R$ "))
if valor_saque <= 0:
    print("Valor inválido para saque.") 
    if valor_saque > saldo:
        print("Saldo insuficiente.")    
    else:
        saldo -= valor_saque
        print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")   
elif valor_saque > saldo:
    print("Saldo insuficiente.")
elif valor_saque > 0:
    saldo -= valor_saque
    print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")   
    if saldo < 100:
        print("Atenção: Seu saldo está abaixo de R$ 100,00.")
    else:
        print("Obrigado por usar nosso banco!")
else:
    print("Operação inválida.")


# Exemplo de If Ternario

saldo = 1000.0  # Saldo inicial
print("Bem-vindo ao banco!")
print(f"Seu saldo atual é: R$ {saldo:.2f}")
valor_saque = float(input("Digite o valor do saque: R$ "))

status = "Saque realizado com sucesso" if saldo >= valor_saque > 0 else "Saldo insuficiente ou valor inválido"

if valor_saque > 0 and valor_saque <= saldo:
    saldo -= valor_saque
    print(f"{status}! Novo saldo: R$ {saldo:.2f}")
elif valor_saque <= 0:
    print("Valor inválido para saque.")
elif valor_saque > saldo:
    print("Saldo insuficiente.")
    saldo -= valor_saque
    print(f"{status}! Novo saldo: R$ {saldo:.2f}") 
else:
    print("Operação inválida.")
