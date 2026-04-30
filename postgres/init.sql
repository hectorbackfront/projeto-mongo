CREATE TABLE documentos (
    id SERIAL PRIMARY KEY,
    dados JSONB NOT NULL,
    criado_em TIMESTAMP DEFAULT NOW()
);