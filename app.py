from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from src.vectorstore.indexer import run_indexing
from src.agents.orchestrator import Orchestrator
from src.logger import logger
from src.config import config
from pathlib import Path
import uvicorn

app = FastAPI(title="Agent IA RAG — RH", version="1.0.0")

# Indexation au démarrage si l'index n'existe pas
if not Path(config.FAISS_INDEX_PATH).exists():
    logger.info("Index FAISS absent — indexation au démarrage...")
    run_indexing()

orchestrator = Orchestrator()


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    agent: str
    query: str
    response: str
    chunks_count: int


@app.get("/", response_class=HTMLResponse)
def index():
    return """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Agent IA RAG — RH</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 40px 20px;
        }
        header {
            text-align: center;
            margin-bottom: 40px;
        }
        header h1 {
            font-size: 2rem;
            color: #38bdf8;
            margin-bottom: 8px;
        }
        header p {
            color: #94a3b8;
            font-size: 0.95rem;
        }
        .badges {
            display: flex;
            gap: 10px;
            justify-content: center;
            margin-top: 12px;
        }
        .badge {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 20px;
            padding: 4px 12px;
            font-size: 0.75rem;
            color: #38bdf8;
        }
        .chat-container {
            width: 100%;
            max-width: 780px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }
        .input-box {
            display: flex;
            gap: 10px;
        }
        input[type="text"] {
            flex: 1;
            padding: 14px 18px;
            border-radius: 12px;
            border: 1px solid #334155;
            background: #1e293b;
            color: #e2e8f0;
            font-size: 1rem;
            outline: none;
            transition: border 0.2s;
        }
        input[type="text"]:focus {
            border-color: #38bdf8;
        }
        button {
            padding: 14px 24px;
            border-radius: 12px;
            border: none;
            background: #38bdf8;
            color: #0f172a;
            font-weight: 700;
            font-size: 1rem;
            cursor: pointer;
            transition: background 0.2s;
        }
        button:hover { background: #7dd3fc; }
        button:disabled { background: #334155; color: #64748b; cursor: not-allowed; }
        .suggestions {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
        }
        .suggestion {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 8px 14px;
            font-size: 0.82rem;
            color: #94a3b8;
            cursor: pointer;
            transition: all 0.2s;
        }
        .suggestion:hover {
            border-color: #38bdf8;
            color: #38bdf8;
        }
        #messages {
            display: flex;
            flex-direction: column;
            gap: 16px;
            margin-top: 10px;
        }
        .message {
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 18px 20px;
        }
        .message .meta {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }
        .agent-tag {
            font-size: 0.75rem;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 20px;
        }
        .PolicyAgent { background: #0c4a6e; color: #38bdf8; }
        .OnboardingAgent { background: #064e3b; color: #34d399; }
        .SearchAgent { background: #3b0764; color: #c084fc; }
        .chunks-tag {
            font-size: 0.75rem;
            color: #64748b;
        }
        .query-text {
            font-size: 0.85rem;
            color: #94a3b8;
            margin-bottom: 10px;
            font-style: italic;
        }
        .response-text {
            font-size: 0.92rem;
            line-height: 1.7;
            color: #e2e8f0;
            white-space: pre-wrap;
        }
        .loading {
            text-align: center;
            color: #38bdf8;
            font-size: 0.9rem;
            padding: 20px;
            display: none;
        }
        footer {
            margin-top: 50px;
            color: #475569;
            font-size: 0.78rem;
            text-align: center;
        }
    </style>
</head>
<body>
    <header>
        <h1>🤖 Agent IA RAG — RH</h1>
        <p>Système multi-agents de recherche documentaire RH</p>
        <div class="badges">
            <span class="badge">LangChain</span>
            <span class="badge">FAISS</span>
            <span class="badge">fastembed</span>
            <span class="badge">FastAPI</span>
        </div>
    </header>

    <div class="chat-container">
        <div class="suggestions">
            <span class="suggestion" onclick="ask(this)">Combien de jours de congés payés ?</span>
            <span class="suggestion" onclick="ask(this)">Étapes d'intégration nouveau collaborateur ?</span>
            <span class="suggestion" onclick="ask(this)">Règles du télétravail ?</span>
            <span class="suggestion" onclick="ask(this)">Combien de RTT par an ?</span>
        </div>

        <div class="input-box">
            <input type="text" id="queryInput" placeholder="Posez votre question RH..." 
                   onkeydown="if(event.key==='Enter') sendQuery()"/>
            <button id="sendBtn" onclick="sendQuery()">Envoyer</button>
        </div>

        <div class="loading" id="loading">⏳ Recherche en cours...</div>
        <div id="messages"></div>
    </div>

    <footer>Projet portfolio — Hamid DO REGO | Python · LangChain · FAISS · FastAPI</footer>

    <script>
        function ask(el) {
            document.getElementById('queryInput').value = el.textContent;
            sendQuery();
        }

        async function sendQuery() {
            const input = document.getElementById('queryInput');
            const query = input.value.trim();
            if (!query) return;

            const btn = document.getElementById('sendBtn');
            const loading = document.getElementById('loading');
            btn.disabled = true;
            loading.style.display = 'block';

            try {
                const res = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ query })
                });
                const data = await res.json();
                addMessage(data);
                input.value = '';
            } catch (e) {
                console.error(e);
            } finally {
                btn.disabled = false;
                loading.style.display = 'none';
            }
        }

        function addMessage(data) {
            const container = document.getElementById('messages');
            const div = document.createElement('div');
            div.className = 'message';
            div.innerHTML = `
                <div class="meta">
                    <span class="agent-tag ${data.agent}">${data.agent}</span>
                    <span class="chunks-tag">📄 ${data.chunks_count} chunk(s) retrieved</span>
                </div>
                <div class="query-text">❓ ${data.query}</div>
                <div class="response-text">${data.response}</div>
            `;
            container.prepend(div);
        }
    </script>
</body>
</html>
"""


@app.post("/chat", response_model=QueryResponse)
def chat(request: QueryRequest):
    logger.info(f"[API] Requête reçue : {request.query}")
    result = orchestrator.chat(request.query)
    return QueryResponse(
        agent=result["agent"],
        query=result["query"],
        response=result["response"],
        chunks_count=result.get("chunks_count", 0)
    )


@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0.0"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)