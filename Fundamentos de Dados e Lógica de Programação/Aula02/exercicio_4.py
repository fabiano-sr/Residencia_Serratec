horas_trab = int(input("Digite as horas trabalhadas no ano: "))
horas_extra = int(input("Digite as horas extra no ano: "))

salario = horas_trab * 10.00 + horas_extra * 15.00


print(f"O valor para {horas_extra} horas trabalhadas é: R$ {horas_trab * 10.00:.2f}")
print(f"O valor para {horas_extra} horas extras é: R$ {horas_extra * 15.00:.2f}")
print(f"O salário anual é de {salario}")