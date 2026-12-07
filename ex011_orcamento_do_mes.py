#Cria uma função acima_do_limite(totais, orcamento, limite) que retorna uma lista com as categorias que passaram desse limite.
def acima_do_limite(totais, orcamento, limite):
    acima_limite = []
    for categoria, valor in totais.items():
        if valor / orcamento[categoria] > limite:
            acima_limite.append(categoria)
    return acima_limite


orcamento = {"Mercado": 800.00, "Transporte": 300.00, "Lazer": 200.00, "Contas": 450.00}

gastos = [
    {"categoria": "Mercado", "valor": 450.00},
    {"categoria": "Transporte", "valor": 120.00},
    {"categoria": "Lazer", "valor": 150.00},
    {"categoria": "Mercado", "valor": 390.00},
    {"categoria": "Contas", "valor": 430.00},
    {"categoria": "Lazer", "valor": 90.00},
]

#Monta um dicionário totais com o gasto total de cada categoria. O programa monta sozinho, sem você escrever as categorias à mão
totais = {}
for gasto in gastos:
    categoria = gasto['categoria']
    if categoria in totais:
        totais[categoria] += gasto['valor']
    else:
        totais[categoria] = gasto['valor']

#Mostra, para cada categoria, quanto gastou, o orçamento e o % usado.
for categoria, valor in totais.items():
    print(f"{categoria}: R$ {valor:.2f} de R$ {orcamento[categoria]:.2f} ({valor/orcamento[categoria]:.1%})")

#Pede ao usuário um limite em % (ele digita 90, por exemplo).
limite = float(input("Digite o limite desejado pra cada orçamento (%): "))

acima_limite = acima_do_limite(totais, orcamento, limite / 100)
if acima_limite:
    print(f"Categorias acima do limite {limite:.0f}%: {", ".join(acima_limite)}")
else:
    print("Nenhuma categoria acima do limite!")