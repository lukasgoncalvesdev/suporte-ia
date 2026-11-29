import chromadb
import ollama
import streamlit as st

st.set_page_config(page_title="Suporte de Internet e Wi-Fi", page_icon="📡")

st.title("📡 Suporte de Internet e Wi-Fi")
st.write("Descreva seu problema e eu busco a solução nos guias de ajuda.")


@st.cache_resource
def carregar_colecao():
    cliente = chromadb.PersistentClient(path="banco")
    return cliente.get_collection("suporte")


colecao = carregar_colecao()

pergunta = st.text_input("Qual é o seu problema?", placeholder="Ex.: luz vermelha piscando")

if st.button("Buscar solução") and pergunta.strip():
    with st.spinner("Procurando nos guias..."):
        emb = ollama.embed(model="nomic-embed-text", input=pergunta)["embeddings"][0]
        resultado = colecao.query(query_embeddings=[emb], n_results=1)

        contexto = resultado["documents"][0][0]
        fonte = resultado["metadatas"][0][0]["fonte"]

        prompt = f"""Você é um atendente de suporte técnico de internet e Wi-Fi.
Abaixo está um guia de ajuda que provavelmente responde ao problema do cliente.
Use este guia para explicar ao cliente como resolver o problema, em português,
com passos curtos e claros. Seja direto e não invente passos que não estejam no guia.

GUIA:
{contexto}

PROBLEMA DO CLIENTE: {pergunta}

RESPOSTA:"""

        resposta = ollama.chat(
            model="llama3.2:3b",
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.2},
        )

    st.subheader("Resposta")
    st.write(resposta["message"]["content"])
    st.caption(f"📄 Fonte consultada: {fonte}")

