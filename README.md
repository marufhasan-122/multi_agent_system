# 🤖 Advanced Multi-Agent System with FastAPI

**Python • FastAPI • Multi-Agent AI**

A sophisticated and scalable **multi-agent system** designed with **Python** and **FastAPI**. This project demonstrates collaborative AI agents, where each agent specializes in a unique task to process user queries, extract meaningful information, and generate comprehensive, human-like responses from a given knowledge base.

---

## ✨ Key Features

* 🧠 **Multi-Agent Architecture**: Modular design with specialized agents for retrieval, ranking, extraction, summarization, and response generation.
* ⚡ **High Performance**: Built on **FastAPI** for lightning-fast API performance.
* 🔍 **Intelligent Query Processing**: Understands user queries and fetches the most relevant information.
* 📊 **Dynamic Ranking**: Ranks documents based on relevance for higher-quality results.
* 🛠️ **Easy Setup**: Simple and reproducible environment setup using **Conda**.
* 🧪 **Well-Tested**: Includes unit tests to ensure reliability and correctness.

---

## 🧠 How It Works: The Agent Pipeline

The system processes a user query through a **sequential pipeline of specialized agents**, ensuring a structured and intelligent response.

1. 🔍 **Retriever** – Searches the knowledge base for relevant documents.
2. 📊 **Ranker** – Ranks retrieved documents based on query relevance.
3. 🔎 **Extractor** – Extracts key entities and keywords from top-ranked documents.
4. 📝 **Summarizer** – Condenses extracted information into a concise summary.
5. 💬 **Responder** – Generates a user-friendly final answer.
6. 🎯 **Orchestrator** – Coordinates the entire workflow.

---

## 📁 Project Structure

```text
multi_agent_system/
│
├── app/                     # Main application package
│   ├── main.py              # FastAPI application entry point
│   ├── api.py               # API router and endpoints
│   ├── schemas.py           # Pydantic models for request/response
│   └── agents/              # Core agent logic
│       ├── retriever.py
│       ├── ranker.py
│       ├── extractor.py
│       ├── summarizer.py
│       ├── responder.py
│       └── orchestrator.py
│
├── data/                    # Data directory
│   └── docs.txt             # Sample knowledge base
│
├── tests/                   # Unit tests
│   └── test_orchestrator.py
│
├── environment.yml          # Conda environment file
├── requirements.txt         # Pip requirements file
├── .gitignore
└── README.md
```

---

## 🚀 Setup & Run Instructions

### Prerequisites

* Python **3.10+**
* **Conda** (recommended) or **pip**

---

### Step 1: Clone the Repository

```bash
git clone (https://github.com/marufhasan-122/multi_agent_system)
cd multi_agent_system
```

---

### Step 2: Set Up the Environment

#### ✅ Using Conda (Recommended)

```bash
conda env create -f environment.yml
conda activate multi-agent-env
```

#### 🔁 Using Pip (Alternative)

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

---

### Step 3: Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

👉 **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📡 API Endpoints

| Endpoint  | Method | Description                               |
| --------- | ------ | ----------------------------------------- |
| `/`       | GET    | Welcome message and available endpoints   |
| `/health` | GET    | Health check and active agents            |
| `/query`  | POST   | Process a user query and return an answer |

---

## 📘 Interactive API Docs

* **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Usage Examples

### Using `curl`

```bash
# Health Check
curl.exe http://127.0.0.1:8000/health

# Query Endpoint
curl.exe -X POST "http://127.0.0.1:8000/query" \
  -H "Content-Type: application/json" \
  -d "{\"query\": \"What is FastAPI and its features?\"}"
```

---

### Using a Python Client

```python
import requests
import json

API_URL = "http://127.0.0.1:8000/query"

payload = {
    "query": "Explain the architecture of this multi-agent system."
}

response = requests.post(API_URL, json=payload)

if response.status_code == 200:
    print(json.dumps(response.json(), indent=2))
else:
    print(f"Error: {response.status_code}")
    print(response.text)
```

---

## 🧪 Testing

This project includes unit tests for the **OrchestratorAgent**.

Run tests from the project root:

```bash
pytest
```

Verbose output:

```bash
pytest -v
```

---

## 🛠️ Tech Stack

* **Framework**: FastAPI
* **Language**: Python
* **ASGI Server**: Uvicorn
* **Data Validation**: Pydantic
* **Testing**: Pytest
* **Environment Management**: Conda

---

## 📄 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

## 🤝 Contributing

Contributions are welcome and appreciated! 🚀

1. Fork the project
2. Create your feature branch:

   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. Commit your changes:

   ```bash
   git commit -m "Add some AmazingFeature"
   ```
4. Push to the branch:

   ```bash
   git push origin feature/AmazingFeature
   ```
5. Open a Pull Request

---

⭐ If you like this project, don’t forget to give it a star!
