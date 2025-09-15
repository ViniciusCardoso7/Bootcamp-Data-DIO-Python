print(True and True)
print(True and False)
print(False and True)   
print(False and False)  
print("--------------")
print(True or True)
print(True or False)    
print(False or True)
print(False or False)   



saldo=1000
saque= 250
limite= 200

contaespecial= True

exp = saldo>= saque and saque<=limite or contaespecial and saldo >= saque
print("Saque autorizado:", exp)
print("Saldo atual:", saldo)
print("Saque autorizado:", exp)

exp_2= (saldo>= saque and saque<=limite) or (contaespecial and saldo >= saque)
print("Saque autorizado:", exp_2)
print("Saldo atual:", saldo)
print("Saque autorizado:", exp_2)


