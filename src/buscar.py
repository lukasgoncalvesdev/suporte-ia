import chromadb
import ollama

cliente = chromadb.PersistentClient(path="banco")
colecao = cliente.get_collection("suporte")

pergunta = input("Descreva seu problema: ")

resposta = ollama.embed(model="nomic-embed-text", input=pergunta)
embedding = resposta["embeddings"][0]

resultados = colecao.query(query_embeddings=[embedding], n_results=2)

print("\nDocumentos mais relevantes:\n")
for fonte, distancia in zip(resultados["metadatas"][0], resultados["distances"][0]):
    print(f"- {fonte['fonte']} (distância: {distancia:.2f})")

