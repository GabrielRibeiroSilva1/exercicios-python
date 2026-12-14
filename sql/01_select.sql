-- Mostra descrição e valor dos gastos
SELECT descricao, valor
FROM gastos;

-- Mostra descrição, data e valor gasto ordenado pelo maior gasto
SELECT data, descricao, valor
FROM gastos
ORDER BY valor DESC;

-- Mostra os 3 maiores gastos
SELECT descricao, valor
FROM gastos
ORDER BY valor DESC
LIMIT 3;

-- Mostra os gastos multiplicados por 12
SELECT descricao, valor * 12 AS gastos_anuais
FROM gastos
ORDER BY valor DESC;