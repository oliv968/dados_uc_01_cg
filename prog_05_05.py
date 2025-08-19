# Faça um programa que receba do usuário o nome e a idade de 10 pessoas. Ao final
#mostre a soma e a média das idades.

# Entrada dos dados
soma = 0
# Processamento dos dados
for i in range(10):
    nome = input('Informe o nome : ')
    idade = int(input(f'Informe a sua idade: ')) 
    soma = soma + idade

    media = soma / (i+1)
    print(f'A soma das idades foi {soma} anos.')
    print(f'A Média das Idades fi {media:.1f} anos.')


    
    