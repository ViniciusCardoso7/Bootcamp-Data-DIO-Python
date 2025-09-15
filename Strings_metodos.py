#Exemplos de metodos de Strings
texto = "VinInicius"  

print(texto.lower())        # Converte para minúsculas
print(texto.upper())        # Converte para maiúsculas
print(texto.capitalize())   # Primeira letra maiúscula
print(texto.title())        # Primeira letra de cada palavra maiúscula

frase = "   Olá, Mundo!   "

print(frase)
print(frase.strip())        # Remove espaços em branco nas extremidades
print(frase.lstrip())       # Remove espaços em branco à esquerda   
print(frase.rstrip())       # Remove espaços em branco à direita

menu = "Python"

print("#######" + menu + "#######")
print(menu.center(20, '#'))  # Centraliza com preenchimento de '-'
print("-".join(menu))        # Junta caracteres com '-'
