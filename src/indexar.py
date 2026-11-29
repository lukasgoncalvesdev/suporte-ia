import os
import chromadb
import ollama

PASTA_DOCS = "docs"
PASTA_BANCO = "banco"

cliente = chromadb.PersistentClient(path=PASTA_BANCO)

# apaga a coleção antiga (se existir) para reindexar do zero
try:
    cliente.delete_collection("suporte")
except Exception:
    pass

colecao = cliente.create_collection("suporte")

for nome_arquivo in sorted(os.listdir(PASTA_DOCS)):
    if not nome_arquivo.endswith(".txt"):
        continue

    caminho = os.path.join(PASTA_DOCS, nome_arquivo)
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()

    # transforma o texto em embedding usando o Ollama
    resposta = ollama.embed(model="nomic-embed-text", input=texto)
    embedding = resposta["embeddings"][0]

    colecao.add(
        ids=[nome_arquivo],
        documents=[texto],
        embeddings=[embedding],
        metadatas=[{"fonte": nome_arquivo}],
    )
    print(f"Indexado: {nome_arquivo}")

print("Pronto! Documentos guardados no banco.")

