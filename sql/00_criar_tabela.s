-- Cria tabela gastos
CREATE TABLE gastos (
    id INTEGER PRIMARY KEY,
    data TEXT,
    descricao TEXT,
    categoria TEXT,
    valor REAL
);

-- Insere dados de exemplo
INSERT INTO gastos (data, descricao, categoria, valor) VALUES
('2026-12-01', 'Supermercado', 'Mercado', 312.40),
('2026-12-02', 'Conta de luz', 'Moradia', 189.90),
('2026-12-03', 'Gasolina', 'Transporte', 150.00),
('2026-12-04', 'Padaria', 'Mercado', 28.50),
('2026-12-05', 'Internet', 'Moradia', 99.90),
('2026-12-06', 'Pizza', 'Lazer', 72.00),
('2026-12-08', 'Farmácia', 'Saúde', 45.80),
('2026-12-09', 'Supermercado', 'Mercado', 254.10),
('2026-12-10', 'Cinema', 'Lazer', 60.00),
('2026-12-11', 'Gasolina', 'Transporte', 140.00),
('2026-12-12', 'Açougue', 'Mercado', 98.70),
('2026-12-13', 'Consulta', 'Saúde', 180.00);