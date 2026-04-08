total_excelente = 0
total_ruim = 0
total_bom = 0


for i in range(50):
    input("Digite seu nome: ")
    int(input("Digite sua idade: "))
    opiniao = int(input("Sua opinião (1-Excelente, 2-Bom, 3-Ruim): "))

    if opiniao == 1:
         total_excelente = total_excelente + 1
    elif opiniao == 2:
        total_bom = total_bom + 1
    elif opiniao == 3:
        total_ruim = total_ruim + 1

print("Quantidade de excelentes:", total_excelente)
print("Quantidades de bons:", total_bom)
print("Quantidade de ruins:", total_ruim)