# Exemplo de fatiamento de Strings

nome="Vinicius Cardoso Oliveira Gonçalves"

print(nome[0])      # Fatiamento do índice 0
print(nome[0:9])    # Fatiamento do índice 0 ao 8
print(nome[10:18])  # Fatiamento do índice 10 ao 17
print(nome[19:])    # Fatiamento do índice 19 até o final
print(nome[:8])     # Fatiamento do início até o índice 7
print(nome[10::2])  # Fatiamento do índice 10 até o final, pulando de 2 em 2
print(nome[::3])    # Fatiamento do início até o final, pulando de 3 em 3
print(nome[-1])     # Fatiamento do último índice
print(nome[-5:])    # Fatiamento dos últimos 5 caracteres
print(nome[::-1])   # Fatiamento do início até o final, invertendo a string

