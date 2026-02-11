"""
Liquid Galaxy Wiki - Create Embeddings
Model: embeddinggemma (Running via Ollama)

This script:
1. Loads parsed wiki files from 'LG_wiki_parsed'
2. Splits them into chunks
3. Uses Ollama's 'embeddinggemma' to turn text into embeddings
4. Saves everything to 'wiki_embeddings_gemma'
"""

import os
import json
from tqdm import tqdm
import ollama

# CONFIGURATION
MODEL_NAME = "embeddinggemma"
INPUT_DIR = os.path.join(os.path.dirname(__file__), "LG_wiki_parsed")
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings_gemma")

def chunk_text(text, size=800, overlap=100):
    chunks = []
    for i in range(0, len(text), size - overlap):
        chunks.append(text[i : i + size])
    return chunks

def run_creation():
    print(f"--> Using Ollama model: {MODEL_NAME}")
    print(f"--> Reading files from {INPUT_DIR}...")
    
    data_to_save = []
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".md")]
    
    if not files:
        print(f"--> Error: No .md files found in {INPUT_DIR}")
        return

    for filename in tqdm(files, desc="Processing Files"):
        with open(os.path.join(INPUT_DIR, filename), "r", encoding="utf-8") as f:
            content = f.read()
            
        chunks = chunk_text(content)
        for chunk_text_part in chunks:
            data_to_save.append({
                "source": filename,
                "text": chunk_text_part
            })

    print(f"--> Encoding {len(data_to_save)} chunks via Ollama...")
    
    for item in tqdm(data_to_save, desc="Generating"):
        try:
            response = ollama.embeddings(model=MODEL_NAME, prompt=item["text"])
            item["embedding"] = response["embedding"]
        except Exception as e:
            print(f"\n--> Error encoding chunk from {item['source']}: {e}")
            item["embedding"] = None

    data_to_save = [item for item in data_to_save if item["embedding"] is not None]

    print(f"--> Saving {len(data_to_save)} embeddings to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, indent=2)

    print("\nSuccess!")

if __name__ == "__main__":
    run_creation()
