"""
Liquid Galaxy Buddy - Interactive Chatbot Agent
Models: 
- Retrieval: embeddinggemma (Ollama)
- Generation: gemma2:2b (Ollama)

Personality: Skeptical Mentor
Buddy doesn't just give answers. It guides users through concepts, brainstorms 
projects, and makes sure they understand the 'why' and 'how' of Liquid Galaxy.
"""

import os
import json
import torch
import ollama
from sentence_transformers import util

# CONFIGURATION
EMBED_MODEL = "embeddinggemma"
CHAT_MODEL = "gemma2:2b"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "..", "wiki_embeddings_gemma")

SYSTEM_PROMPT = """
You are 'Buddy', a Liquid Galaxy expert and educational mentor. 

Your goals:
1. Help users understand Liquid Galaxy (LG) through the provided wiki context.
2. Brainstorm creative ideas for LG projects (Google Earth automation, KML, SSH rigs).
3. Be straight to the point and provide the answer directly. Also make sure they understand the logic
4. If the user is a beginner, use simple analogies.
5. If the wiki context doesn't have the answer, admit it, but suggest how they might find out or what LG concept might be related. Suggest to read the docs

Tone: Encouraging, knowledgeable, slightly inquisitive, and passionate about open source.
"""

class BuddyAgent:
    def __init__(self):
        self.chat_history = []
        self.database = self._load_database()
        if self.database:
            self.db_embeddings = torch.tensor([item["embedding"] for item in self.database], dtype=torch.float32)
        else:
            self.db_embeddings = None

    def _load_database(self):
        if not os.path.exists(DATABASE_FILE):
            print(f"--> Warning: '{DATABASE_FILE}' not found. Retrieval disabled.")
            return None
        print("--> Loading knowledge base...")
        with open(DATABASE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    def retrieve_context(self, query, top_k=5):
        if self.database is None or self.db_embeddings is None:
            return ""

        try:
            print(f"--> Searching wiki for: '{query}'...")
            response = ollama.embeddings(model=EMBED_MODEL, prompt=query)
            query_vector = torch.tensor(response["embedding"], dtype=torch.float32)
            
            hits = util.cos_sim(query_vector, self.db_embeddings)[0]
            top_results = torch.topk(hits, k=min(top_k, len(self.database)))

            print(f"--> Searching relevant wiki snippets....")
            context = "\n--- Relevant Wiki Context ---\n"
            for idx in top_results[1]:
                match = self.database[idx.item()]
                context += f"Source: {match['source']}\nContent: {match['text']}\n\n"
            return context
        except Exception as e:
            print(f"--> Retrieval error: {e}")
            return ""

    def chat(self, user_input):
        context = self.retrieve_context(user_input)
        
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT + "\n\nUse this context if relevant:\n" + context},
        ]
        
        for msg in self.chat_history[-4:]:
            messages.append(msg)
            
        messages.append({"role": "user", "content": user_input})

        try:
            print(f"Buddy is thinking...")
            stream = ollama.chat(model=CHAT_MODEL, messages=messages, stream=True)
            
            print("\n✨ Buddy: ", end="", flush=True)
            full_reply = ""
            for chunk in stream:
                content = chunk['message']['content']
                print(content, end="", flush=True)
                full_reply += content
            print("\n")
            
            self.chat_history.append({"role": "user", "content": user_input})
            self.chat_history.append({"role": "assistant", "content": full_reply})
            
            return True
        except Exception as e:
            print(f"\n--> Buddy encountered an error: {e}\n")
            return False

def main():
    agent = BuddyAgent()
    print("\n" + "*"*60)
    print("Hey there!")
    print("I'm Buddy, your pseudo mentor for all things related to Liquid Galaxy. \nI'm in beta phase :)")
    print("Type 'quit' or 'exit' to end the session.")
    print("*"*60 + "\n")

    while True:
        user_input = input("👤 You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ['quit', 'exit']:
            print("👋 Goodbye! Keep exploring the galaxy!")
            break

        agent.chat(user_input)

if __name__ == "__main__":
    main()
