-- Mostra os gastos da categoria mercado
SELECT data, descricao, valor
FROM gastos
WHERE categoria = 'Mercado'
ORDER BY valor DESC;

-- Mostra gastos acima de R$100
SELECT descricao, categoria, valor
FROM gastos
WHERE valor > 100
ORDER BY valor DESC;

-- Gasto mais caro da categoria transporte
SELECT descricao,
	valor AS valor_mensal,
	valor * 12 AS gasto_anual
FROM gastos
WHERE categoria = 'Transporte'
ORDER BY gasto_anual DESC
LIMIT 1;