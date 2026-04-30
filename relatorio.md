# Relatório Comparativo: PostgreSQL (JSONB) vs MongoDB
**Atividade:** Manipulação de JSON Profundamente Aninhado (15 Níveis)  
**Aluno:** Hector Marcelo  
**Data:** 30/04/2026

---

## 1. Objetivo

Comparar o comportamento do PostgreSQL (usando o tipo JSONB) e do MongoDB ao armazenar, consultar e navegar em um documento JSON com 15 níveis de aninhamento, avaliando tempo de execução e complexidade de sintaxe.

---

## 2. Ambiente

| Componente | Versão |
|---|---|
| PostgreSQL | 16 |
| MongoDB | 7.0 |
| Python | 3.12 |
| Docker Compose | v2 |
| Sistema Operacional | Ubuntu (WSL) |

Todos os serviços foram orquestrados via **Docker Compose**, com três containers: pg_container (PostgreSQL na porta 5432), mongo_container (MongoDB na porta 27017) e python_container (Python 3.12 para execução dos scripts de inserção).

---

## 3. Estrutura do JSON Inserido

O documento possui 15 níveis de aninhamento, gerado programaticamente via Python:

```json
{
  "nivel1": {
    "nivel2": {
      "nivel3": {
        "...": {
          "nivel14": {
            "valor": "achei! estou no nível 15"
          }
        }
      }
    }
  }
}
```

---

## 4. Missão 1 — Docker Compose

O PostgreSQL foi inicializado com um script init.sql que criou automaticamente a tabela documentos:

```sql
CREATE TABLE documentos (
    id SERIAL PRIMARY KEY,
    dados JSONB NOT NULL,
    criado_em TIMESTAMP DEFAULT NOW()
);
```

O tipo JSONB foi escolhido por ser a forma binária do JSON no PostgreSQL — mais eficiente para consultas e com suporte a indexação.

---

## 5. Missão 2 — Inserção do JSON

A inserção foi realizada via script Python usando os drivers psycopg2 (PostgreSQL) e pymongo (MongoDB). Ambas as inserções foram confirmadas com sucesso.

---

## 6. Missão 3 — Consulta ao 15º Nível

### PostgreSQL

```sql
SELECT dados->'nivel1'->'nivel2'->'nivel3'->'nivel4'
            ->'nivel5'->'nivel6'->'nivel7'->'nivel8'
            ->'nivel9'->'nivel10'->'nivel11'->'nivel12'
            ->'nivel13'->'nivel14'->>'valor'
FROM documentos;
```

**Resultado:** achei! estou no nível 15  
**Tempo:** 46.146 ms

### MongoDB

```js
db.documentos.find(
  {},
  { "nivel1.nivel2.nivel3.nivel4.nivel5.nivel6.nivel7.nivel8.nivel9.nivel10.nivel11.nivel12.nivel13.nivel14.valor": 1, _id: 0 }
)
```

**Resultado:** achei! estou no nível 15  
**Tempo:** 8 ms

---

## 7. Tabela Comparativa

| Critério | PostgreSQL (JSONB) | MongoDB |
|---|---|---|
| **Tempo de consulta** | 46 ms | 8 ms |
| **Sintaxe de navegação** | Operadores `->` encadeados | Notação de ponto |
| **Legibilidade** | Baixa | Alta |
| **Esforço de escrita** | Alto (14 operadores) | Baixo (1 string) |
| **Serialização na inserção** | Necessária | Não necessária |
| **Schema obrigatório** | Sim | Não |

---

## 8. Conclusão

O MongoDB apresentou vantagem clara para JSONs profundamente aninhados: 8ms contra 46ms do PostgreSQL e sintaxe muito mais simples via notação de ponto. O PostgreSQL é mais adequado quando os dados têm estrutura mista relacional+JSON ou quando consistência transacional é crítica.

---

## 9. Estrutura do Repositório

```
projeto-nosql/
├── docker-compose.yml
├── postgres/
│   └── init.sql
├── mongo/
├── insert_data.py
└── RELATORIO.md
```