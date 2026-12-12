# 📡 Internet & Wi-Fi Support Assistant (RAG)

An AI-powered technical support assistant that answers common internet and Wi-Fi problems using a knowledge base of help guides. Built with **Retrieval-Augmented Generation (RAG)** and running **100% locally and for free**.

## Overview

Instead of letting an LLM answer from memory, this project first retrieves the most relevant help guide for the user's problem and then asks the LLM to explain the solution based only on that guide. Every answer shows which document it came from.

## How it works

1. **Indexing**: the guides in `docs/` are converted into embeddings and stored in ChromaDB.
2. **Retrieval**: the user's question is converted into an embedding and compared by meaning (semantic search) with the guides, so "my net is down" can match a guide that says "connected without internet".
3. **Generation**: the best-matching guide is sent to the LLM together with the question, and it writes a clear answer.
4. **Transparency**: the answer is displayed along with the source document.

## Tech stack

- **Python**
- **Ollama**: runs the models locally (`llama3.2:3b` for answers, `nomic-embed-text` for embeddings)
- **ChromaDB**: vector database for semantic search
- **Streamlit**: web interface

## Project structure

```
suporte-ia/
├── docs/            # Knowledge base (help guides in .txt)
├── src/
│   ├── indexar.py   # Builds the vector database from docs/
│   ├── buscar.py    # Semantic search only (for testing retrieval)
│   ├── responder.py # Full RAG pipeline in the terminal
│   └── app.py       # Streamlit web interface
└── README.md
```

## Getting started

**1. Install [Ollama](https://ollama.com) and download the models:**

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

**2. Clone the repository and set up the environment:**

```bash
git clone https://github.com/lukasgoncalvesdev/suporte-ia.git
cd suporte-ia
python3 -m venv venv
source venv/bin/activate
pip install chromadb ollama streamlit
```

**3. Index the documents** (run again whenever you change files in `docs/`):

```bash
python src/indexar.py
```

**4. Start the app:**

```bash
streamlit run src/app.py
```

Then open `http://localhost:8501` and describe a problem, for example: *"red light blinking on my router"*.

## Design decisions

- **Retrieve only the top result** (`n_results=1`): with two documents, the small model got confused by the extra context and answered "I don't know" even though the right guide was present.
- **Low temperature (0.2)**: keeps answers faithful to the guide and reduces made-up steps.
- **Prompt grounded in the guide**: the model is told to use only the provided guide, which reduces hallucinations.
- **Fully local stack**: no API keys or costs, and it works offline after the models are downloaded.

## Limitations

- Small knowledge base (6 guides), so uncovered topics get weaker answers.
- The small local model can be verbose and occasionally misread the guide.
- Vague questions (e.g. "my net is down") produce less precise retrieval than specific ones.
- No automatic evaluation of answer quality yet.

## Roadmap

- [ ] Add more guides to the knowledge base
- [ ] Shorter, more direct answers through prompt tuning
- [ ] 👍/👎 feedback on answers
- [ ] Escalate to a human when retrieval confidence is low
- [ ] Automated tests with pytest
- [ ] Cloud deployment using a free LLM API

## Author

Lukas Gonçalves: [GitHub](https://github.com/lukasgoncalvesdev)
