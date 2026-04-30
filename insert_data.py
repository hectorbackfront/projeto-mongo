import psycopg2
import pymongo
import json

# ── 1. GERA O JSON DE 15 NÍVEIS ──────────────────────────────
def gerar_json_aninhado(niveis):
    documento = {"valor": "achei! estou no nível 15"}
    for i in range(niveis - 1, 0, -1):
        documento = {f"nivel{i}": documento}
    return documento

json_data = gerar_json_aninhado(15)

# ── 2. INSERE NO POSTGRES ─────────────────────────────────────
conn = psycopg2.connect(
    host="postgres",
    database="lab_db",
    user="admin",
    password="senha123"
)
cursor = conn.cursor()
cursor.execute("INSERT INTO documentos (dados) VALUES (%s)", [json.dumps(json_data)])
conn.commit()
cursor.close()
conn.close()
print("✅ Inserido no Postgres!")

# ── 3. INSERE NO MONGO ────────────────────────────────────────
cliente_mongo = pymongo.MongoClient("mongodb://mongo:27017/")
db = cliente_mongo["lab_db"]
colecao = db["documentos"]
colecao.insert_one(json_data)
print("✅ Inserido no Mongo!")