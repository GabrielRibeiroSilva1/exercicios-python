def acima_limite(mes_antes, mes_depois, limite):
    acima_do_limite = []
    for categoria in mes_depois:
        if categoria in mes_antes:
            percentual_variacao = variacao(mes_antes[categoria], mes_depois[categoria])
            if percentual_variacao > limite:
                acima_do_limite.append(categoria)
    return acima_do_limite

def variacao(antes: float, depois: float):
    if antes == 0:
        return None
    return (depois - antes) / antes

novembro = {"Mercado": 820, "Transporte": 150, "Lazer": 300, "Contas": 450, "Farmácia": 80}
dezembro = {"Mercado": 980, "Transporte": 120, "Lazer": 420, "Contas": 450, "Farmácia": 60, "Presentes": 350}

total_novembro = 0
total_dezembro = 0
for categoria in dezembro:
    total_dezembro += dezembro[categoria]
    if categoria in novembro:
        percentual_variacao = variacao(novembro[categoria], dezembro[categoria])
        total_novembro += novembro[categoria]
        print(f"{categoria}: R$ {novembro[categoria]:.2f} -> R$ {dezembro[categoria]:.2f} ({percentual_variacao:+.1%})")
    else:
        print(f"{categoria} -> Nova em dezembro (R$ {dezembro[categoria]:.2f})")

print(f"Total: {total_novembro:.2f} -> {total_dezembro:.2f} ({variacao(total_novembro, total_dezembro):+.1%})")

limite = float(input("Digite o limite desejado para variações de gastos: "))
limite = limite / 100

categorias_acima_limite = acima_limite(novembro, dezembro, limite)

if categorias_acima_limite: 
    print(f"Categoria acima do limite: {", ".join(categorias_acima_limite)}")
else:
    print("Nenhuma categoria excedeu o limite!")