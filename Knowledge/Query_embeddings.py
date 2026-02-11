"""
Liquid Galaxy Wiki - Standalone Query Utility
Model: embeddinggemma (Running via Ollama)

This script allows for quick semantic searching of the Liquid Galaxy wiki 
without the full chatbot interface.
"""

import os
import json
import torch
import ollama
from sentence_transformers import util

# CONFIGURATION
MODEL_NAME = "embeddinggemma"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings_gemma")

def start_querying():
    if not os.path.exists(DATABASE_FILE):
        print(f"--> Error: '{DATABASE_FILE}' not found. Run 'python create_embeddings.py' first!")
        return

    print("--> Loading knowledge base...")
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        database = json.load(f)

    db_embeddings = torch.tensor([item["embedding"] for item in database], dtype=torch.float32)

    print("\n--> Search Utility Ready!")
    
    while True:
        question = input("\nEnter search query (or 'q' to quit): ")
        if question.lower() == 'q':
            break
            
        try:
            response = ollama.embeddings(model=MODEL_NAME, prompt=question)
            question_vector = torch.tensor(response["embedding"], dtype=torch.float32)
            
            hits = util.cos_sim(question_vector, db_embeddings)[0]
            top_results = torch.topk(hits, k=3)

            print("\n" + "="*60)
            print(f"TOP RESULTS FOR: {question}")
            print("="*60)

            for score, idx in zip(top_results[0], top_results[1]):
                match = database[idx.item()]
                print(f"\n[Score: {score:.2f}] | Source: {match['source']}")
                print(f"Content: {match['text']}...")
                print("-" * 40)
        except Exception as e:
            print(f"--> Error: {e}")

if __name__ == "__main__":
    start_querying()
