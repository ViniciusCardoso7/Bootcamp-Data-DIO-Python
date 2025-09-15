#Interpolao com %'s e %d
nome="Vinicius"
idade=26
profissao="Programador"
linguagem="Python"
saldo = 1000.50356

print("O %s tem %d anos e trabalha como %s usando %s" % (nome, idade, profissao, linguagem))


#Metdo format, parecido com metdo da %s

print("O {} tem {} anos e trabalha como {} usando {}".format(nome, idade, profissao, linguagem))
print("O {0} tem {1} anos e trabalha como {2} usando {3}".format(nome, idade, profissao, linguagem))
print("O {n} tem {i} anos e trabalha como {p} usando {l}".format(n=nome, i=idade, p=profissao, l=linguagem))

dados = {"nome": nome, "idade": idade, "profissao": profissao, "linguagem": linguagem}

print("O {nome} tem {idade} anos e trabalha como {profissao} usando {linguagem}".format(**dados))


#Interpolao com f-strings

print(f"O {nome} tem {idade} anos e trabalha como {profissao} usando {linguagem}")
print(f"O {nome} tem {idade + 1} anos e trabalha como {profissao} usando {linguagem}")

#Formatando valores com f-strings
print(f"O {nome} tem {idade} anos e trabalha como {profissao} usando {linguagem}.")
print(f"O {nome} tem {idade} anos e trabalha como {profissao} usando {linguagem}. Seu saldo no banco  de {saldo:.2f}.")