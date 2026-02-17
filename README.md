# Liquid Galaxy Buddy

A chatbot for Liquid Galaxy that uses RAG (Retrieval-Augmented Generation) with local LLMs through Ollama.

![alt text](image.png)

## What It Does

This chatbot helps users learn about Liquid Galaxy. It searches through wiki documentation to give accurate answers to your questions.

## How It Works

```
User Question
     |
     v
Convert question to vector (embedding)
     |
     v
Search wiki database for similar content
     |
     v
Send relevant wiki snippets + question to LLM
     |
     v
Generate and stream response
```

### Step by Step

1. **Building the Knowledge Base** (`Knowledge/create_embeddings.py`):
   - Wiki pages are split into small chunks
   - Each chunk becomes a number vector using `embeddinggemma`
   - Vectors are saved to `wiki_embeddings_gemma`

2. **Finding Relevant Info**:
   - Your question is converted to a vector
   - We find wiki chunks with similar vectors (cosine similarity)
   - Top 5 matching chunks are selected

3. **Generating the Answer**:
   - Selected wiki chunks + your question go to the LLM
   - `gemma2:2b` writes a response based on this context
   - Response appears as it's being written

![alt text](working-1.png)

### Models

| Model | Use | Size |
|-------|-----|------|
| `embeddinggemma` | Converting text to vectors | ~300MB |
| `gemma2:2b` | Writing responses | ~1.6GB |

## Project Structure

```
chotbot-to-host/
├── Knowledge/
│   ├── LG_Chatbot_buddy/
│   │   └── buddy.py              # Command line chatbot
│   ├── LG_Wiki_Docs_html/        # Raw HTML files
│   ├── LG_wiki_parsed/           # Markdown docs
│   ├── create_embeddings.py      # Makes embeddings
│   ├── Query_embeddings.py       # Test queries
│   ├── Scrape_wiki.py            # Downloads wiki
│   ├── split_full_page.py        # Splits documents
│   └── wiki_embeddings_gemma     # Vector database
├── UI/
│   └── ui.py                     # Web interface
├── myenv/                        # Python environment
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.11+
- [Ollama](https://ollama.com/) installed and running
- 8GB+ RAM recommended

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/chotbot-to-hosw.git
cd chotbot-to-hosw
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv myenv
.\myenv\Scripts\Activate.ps1

# Linux/Mac
python -m venv myenv
source myenv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama & Pull Models

Download Ollama from [ollama.com](https://ollama.com/download)

```bash
# Pull required models
ollama pull gemma2:2b
ollama pull embeddinggemma
```

### 5. Run the Application

**Streamlit UI (recommended):**
```bash
streamlit run UI/ui.py
```

**CLI Mode:**
```bash
python Knowledge/LG_Chatbot_buddy/buddy.py
```

### 6. Access the App

Open your browser at: `http://localhost:8501`

## Deployment (AWS EC2 Windows Server)

### 1. Launch EC2 Instance
- AMI: Windows Server 2022
- Instance Type: `t3.xlarge` or `g4dn.xlarge`
- Storage: 50+ GB
- Security Group: Open ports 3389 (RDP), 8501 (Streamlit)

### 2. Install on Server

```powershell
# Install Python
winget install Python.Python.3.11 --source winget

# Install Git
winget install Git.Git --source winget

# Refresh PATH
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Clone and setup
git clone <your-repo-url> C:\app\lg-buddy
cd C:\app\lg-buddy
python -m venv myenv
.\myenv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Install Ollama

```powershell
# Download and install
Invoke-WebRequest -Uri "https://ollama.com/download/OllamaSetup.exe" -OutFile "OllamaSetup.exe"
.\OllamaSetup.exe

# Pull models
ollama pull gemma2:2b
ollama pull embeddinggemma
```

### 4. Run for External Access

```powershell
streamlit run UI/ui.py --server.address 0.0.0.0 --server.port 8501
```

Access at: `http://<EC2-PUBLIC-IP>:8501`

## Regenerating Knowledge Base

If you update the wiki documentation:

```bash
# 1. Scrape wiki (if needed)
python Knowledge/Scrape_wiki.py

# 2. Split documents
python Knowledge/split_full_page.py

# 3. Create embeddings
python Knowledge/create_embeddings.py
```

## Configuration

### Streamlit Config (optional)

Create `.streamlit/config.toml`:

```toml
[server]
port = 8501
address = "0.0.0.0"
headless = true

[browser]
gatherUsageStats = false
```

### Changing Models

Edit model names in `UI/ui.py` or `Knowledge/LG_Chatbot_buddy/buddy.py`:

```python
EMBED_MODEL = "embeddinggemma"  # or any Ollama embedding model
CHAT_MODEL = "gemma2:2b"        # or llama3, mistral, etc.
```

## Features

- **Semantic Search**: Finds relevant wiki content using embeddings
- **Conversational**: Maintains chat history for context
- **Streaming Responses**: Shows responses as they are generated
- **Knowledge Base**: Built from LG Wiki documentation
- **Web Interface**: Simple Streamlit UI
- **Local LLMs**: Runs on your machine, no external API needed

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ollama` not recognized | Restart terminal or refresh PATH |
| Model not found | Run `ollama pull <model-name>` |
| Knowledge base not found | Ensure `wiki_embeddings_gemma` exists in Knowledge/ |
| Port 8501 in use | Use `--server.port 8502` |
| Slow responses | Use a smaller model or upgrade hardware |

## Contributing

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

---

Made for the Liquid Galaxy community
