var_verdade = True
var_falso = False

print(type(var_verdade), type(var_falso))

if var_verdade == True:
    print('Var verdade é: ', var_verdade)

if 2 > 1:
    print('2 é maior que 1')

print(not True)

print('Opções:\n1 - Escreva Ana\n2 - Escreva Maria\n3 - Escreva João')
opcao = input('Escolha uma opção: ')
if opcao == '1':
    print('Ana')
elif opcao == '2':
    print('Maria')
elif opcao == '3':
    print('Joao')
else:
    print('Opção inválida')


idade = 50

if not idade == 50:
    print("Você não tem 50 anos")
else:
    print("Você tem 50 anos")