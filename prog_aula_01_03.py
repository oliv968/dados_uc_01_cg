#Faça um programa que obtenha o valor para a variável HT (horas trabalhadas no mês), obtenha o valor para a variável VH (valor hora trabalhada), obtenha o valor para a variável PD (percentual de desconto) e calcule o salário bruto => SB = HT * VH, mais o total de desconto => TD = (PD/100)*SB e o salário líquido => SL = SB – TD. Apresentando ao final o Salário Liquido.

vh = float(input('informe o valor da hora trabalhada: '))
vt = float(input('informe a quantidade de horas trabalhada'))
ht = float(input('Informe a quantidade de horas trabalhada:'))
pd =float(input('Informe o percentual de desconto:'))

# Processamento dos dados
sb = vh * ht
td = (pd/100) * sb
sl = sb - td

# Sa´da dos dados
print('O Salário Líquido é R$',sl)

