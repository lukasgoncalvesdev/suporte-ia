import chromadb
import ollama

cliente = chromadb.PersistentClient(path="banco")
colecao = cliente.get_collection("suporte")

pergunta = input("Descreva seu problema: ")

# 1. busca o trecho mais relevante
resposta_emb = ollama.embed(model="nomic-embed-text", input=pergunta)
embedding = resposta_emb["embeddings"][0]
resultados = colecao.query(query_embeddings=[embedding], n_results=1)

contexto = resultados["documents"][0][0]
fonte = resultados["metadatas"][0][0]["fonte"]

# 2. monta o prompt
prompt = f"""Você é um atendente de suporte técnico de internet e Wi-Fi.
Abaixo está um guia de ajuda que provavelmente responde ao problema do cliente.
Use este guia para explicar ao cliente como resolver o problema, em português,
com passos curtos e claros. Não invente passos que não estejam no guia.

GUIA:
{contexto}

PROBLEMA DO CLIENTE: {pergunta}

RESPOSTA:"""

# 3. pede pro LLM escrever a resposta
print("\nPensando...\n")
resposta = ollama.chat(
    model="llama3.2:3b",
    messages=[{"role": "user", "content": prompt}],
    options={"temperature": 0.2},
)

print(resposta["message"]["content"])
print("\nFonte consultada:", fonte)

