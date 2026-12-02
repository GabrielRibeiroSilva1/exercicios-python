LIMITE = 500

def filtrar_saidas(movimentos, valor_minimo):
    resultado = []
    for movimento in movimentos:
        if movimento["tipo"] == "saida" and movimento["valor"] > valor_minimo:
            resultado.append(movimento)
    return resultado

movimentos = [
    {"dia": 5,  "tipo": "entrada", "descricao": "Salário",     "valor": 3200.00},
    {"dia": 6,  "tipo": "saida",   "descricao": "Aluguel",     "valor": 900.00},
    {"dia": 8,  "tipo": "saida",   "descricao": "Mercado",     "valor": 412.30},
    {"dia": 10, "tipo": "saida",   "descricao": "Internet",    "valor": 99.90},
    {"dia": 14, "tipo": "entrada", "descricao": "Pix freela",  "valor": 250.00},
    {"dia": 15, "tipo": "saida",   "descricao": "Farmácia",    "valor": 67.40},
    {"dia": 20, "tipo": "saida",   "descricao": "Gasolina",    "valor": 180.00},
    {"dia": 22, "tipo": "saida",   "descricao": "Restaurante", "valor": 135.50},
]

entradas_total = 0
saidas_total = 0
descricao_maior_saida = ""
valor_maior_saida = 0

for item in movimentos:
    if item["tipo"] == "saida":
        saidas_total += item["valor"]
        if item["valor"] > valor_maior_saida:
            valor_maior_saida = item["valor"] 
            descricao_maior_saida = item["descricao"]   
    elif item["tipo"] == "entrada":
        entradas_total += item["valor"]

saidas_grandes = filtrar_saidas(movimentos, LIMITE)

saldo = entradas_total - saidas_total

print(f"Entradas: R$ {entradas_total:.2f}")
print(f"Saídas: R$ {saidas_total:.2f}")
print(f"Saldo: R$ {saldo:.2f} ({saldo / entradas_total:.1%} das entradas)")
print(f"Maior saída: {descricao_maior_saida} (R$ {valor_maior_saida:.2f})")
print(f"Saídas acima de R$ {LIMITE:.2f}:")
for saida in saidas_grandes:
    print(f"- {saida['descricao']}: R$ {saida['valor']:.2f}")
