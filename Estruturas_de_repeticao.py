 #Exemplo de estrutura de Repetição For
texto = input("Informe um texto: ")
VOGAIS = "aeiouAEIOU" 

for letra in texto:
    if letra.upper() in VOGAIS:
        print(f"{letra} é uma vogal.")  
    else:
        print(f"{letra} é uma consoante.")
print("Numero total de vogais no texto:", sum(1 for letra in texto if letra in VOGAIS))

#Exemplo de estrutura de Repetição For Interavel
for numero in range(1, 11):
    print(f"Tabuada do {numero}:")
    for multiplicador in range(1, 11):
        resultado = numero * multiplicador
        print(f"{numero} x {multiplicador} = {resultado}")
    print()  # Linha em branco entre as tabuadas    

#Exemplo de estrutura de Repetição While
opcao = ''
while opcao != '3':
    print("Menu:")
    print("1. Ver saldo")
    print("2. Fazer depósito")
    print("3. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        print("Seu saldo é R$ 1000,00")  # Exemplo fixo de saldo
    elif opcao == '2':
        valor_deposito = float(input("Digite o valor do depósito: R$ "))
        if valor_deposito > 0:
            print(f"Depósito de R$ {valor_deposito:.2f} realizado com sucesso!")
        else:
            print("Valor inválido para depósito.")
            break
    elif opcao == '3':
        print("Saindo do sistema. Obrigado por usar nosso banco!")
    else:
        print("Opção inválida. Tente novamente.")
else:
    print("Programa encerrado.")

