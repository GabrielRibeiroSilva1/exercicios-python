# Exercícios de Python

Repositório com meus estudos e minha evolução em Python. Aqui resolvo pequenos problemas do dia a dia, ligados a hábitos e finanças pessoais.

Atualizo sempre que concluo um novo exercício, com meta semanal.

## Exercícios

| # | Exercício | O que faz | Conceitos |
|---|---|---|---|
| 1 | [ex001_orcamento_diario.py](ex001_orcamento_diario.py) | Calcula o excesso ou a sobra do orçamento diário. | `if`, `input`, `print` |
| 2 | [ex002_revisao_semana.py](ex002_revisao_semana.py) | Faz a revisão dos gastos da semana e apresenta um resumo. | `for`, listas |
| 3 | [ex003_rastreador_habitos.py](ex003_rastreador_habitos.py) | Calcula o aproveitamento dos hábitos diários durante a semana. | `for`, maior valor, dicionários |
| 4 | [ex004_calculadora_reserva_emergencia.py](ex004_calculadora_reserva_emergencia.py) | Calcula quantos meses faltam para montar a reserva de emergência. | funções com `return`, `math.ceil` |
| 5 | [ex005_analise_gastos_categoria.py](ex005_analise_gastos_categoria.py) | Calcula os gastos por categoria e apresenta os maiores gastos. | dicionários, `for`, maior valor, percentual |
| 6 | [ex006_controle_habitos_semanais.py](ex006_controle_habitos_semanais.py) | Resume o aproveitamento dos hábitos semanais. | lista de dicionários, `//` e `%`, f-strings |
| 7 | [ex007_calculo_meta_financeira.py](ex007_calculo_meta_financeira.py) | Mostra em quantos meses a meta é batida, o saldo final e quanto rendeu de juros. | `while`, juros compostos, validação de entrada |
| 8 | [ex008_controle_gastos_diario.py](ex008_controle_gastos_diario.py) | Lista os gastos do dia e emite um alerta ao chegar perto do limite. | menu com `while True` + `break`, funções, `not in` |
| 9 | [ex009_gasto_por_categoria.py](ex009_gasto_por_categoria.py) | Soma os gastos e mostra o total e o percentual por categoria. | dicionário montado pelo programa, `in`, soma por chave (`+=`), `.items()`, `:.1%` |
| 10 | [Extrato do mês](ex010_extrato_do_mes.py) | Soma entradas e saídas, calcula o saldo e mostra as saídas acima de um valor | função que retorna lista, maior valor sem max(), `and`, constantes |
| 11 | [Orçamento x gastos do mês](ex011_orcamento_do_mes.py) | Compara o gasto de cada categoria com o orçamento e lista as que passaram do limite digitado | dicionário montado pelo programa, busca por chave (`orcamento[categoria]`), lista vazia no `if`, % → decimal |
| 12 | [Variação de gastos](ex012_variacao_de_gastos.py) | Compara os gastos de dois meses por categoria, mostra a variação em % (com sinal), aponta categorias novas e lista as que subiram acima do limite digitado | fórmula de variação (depois − antes) ÷ antes, `:+.1%` no f-string, `in` para achar categoria nova, função chamando outra função |
| 13 | [Mercado mês a mês](ex013_mercado_mes_a_mes.py) | Mostra a variação mensal dos gastos e qual mês teve o maior aumento | variável `anterior`, `None`, `:.2%`, condição compara até os decimais |

## Como executar

Com o Python instalado, rode no terminal, dentro da pasta do repositório:

```
python ex001_orcamento_diario.py
```
