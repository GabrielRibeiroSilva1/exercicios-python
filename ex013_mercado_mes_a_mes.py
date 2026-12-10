def variacao(antes: float, depois: float):
    if antes == 0:
        return None
    return (depois - antes) / antes

gastos = [
    {"mes": "setembro", "valor": 800},
    {"mes": "outubro", "valor": 880},
    {"mes": "novembro", "valor": 836},
    {"mes": "dezembro", "valor": 920},
]

maior_variacao = 0
mes_maior_variacao = ""
anterior = None
for mes in gastos:
    if anterior is None:
        print(f"{mes['mes']}: R$ {mes['valor']:.2f} (primeiro mês)")
    else:
        variacao_mes = variacao(anterior, mes["valor"])
        print(f"{mes['mes']}: R$ {mes['valor']:.2f} ({variacao_mes:+.2%})")
        if variacao_mes > maior_variacao:
            maior_variacao = variacao_mes
            mes_maior_variacao = mes["mes"]
    anterior = mes["valor"]  

print(f"O mês de {mes_maior_variacao} foi o mês com o maior aumento! Com uma variação de {maior_variacao:.2%}")
