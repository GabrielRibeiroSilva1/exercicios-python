-- Mostra gastos da categoria mercado e que são maiores que 100.
SELECT descricao, categoria, valor
FROM gastos
WHERE valor > 100 AND categoria = 'Mercado'
ORDER BY valor DESC;

-- Mostra gastos das categorias Lazer e Saúde, ordenados por categoria depois valor
SELECT descricao, categoria, valor
FROM gastos
WHERE categoria = 'Saúde'
	OR categoria = 'Lazer'
ORDER BY categoria, valor DESC;

-- Mostra gastos das categorias Moradia e Transporte, ordenados por categoria depois valor
SELECT descricao, categoria, valor
FROM gastos
WHERE categoria IN ('Moradia', 'Transporte')
ORDER BY categoria, valor DESC;

-- Mostra gastos entre 50 e 100, ordenados do menor para maior usando BETWEEN
SELECT descricao, valor	
FROM gastos
WHERE valor BETWEEN 50 AND 100
ORDER BY valor;

-- Mostra gastos entre 50 e 100, ordenados do menor para maior usando operadores de comparação
SELECT descricao, valor
FROM gastos
WHERE valor >= 50 
	AND valor <=100
ORDER BY valor;

-- Mostra gastos que começam com a letra 'P'
SELECT descricao, valor
FROM gastos
WHERE descricao LIKE 'P%';

-- Mostra gastos que contém 'mercado'
SELECT descricao, valor
FROM gastos
WHERE descricao LIKE '%mercado%';


