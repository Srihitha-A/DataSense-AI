import numpy as np                  
from google import genai            
from pypdf import PdfReader         
from core import llm                

client = None                       

def embed(texts):                   
    global client
    client = client or genai.Client()                    
    r = client.models.embed_content(model="gemini-embedding-001", contents=texts)
    v = np.array([e.values for e in r.embeddings])       
    return v / np.linalg.norm(v, axis=1, keepdims=True)  

def build_index(pdf):               
    chunks, sources = [], []
    for p, page in enumerate(PdfReader(pdf).pages, 1):   
        text = page.extract_text() or ""
        for i in range(0, len(text), 800):               
            chunks.append(text[i:i + 1000])              
            sources.append(f"page {p}")
    if not chunks:                                       
        raise ValueError("PDF lo text dorakaledu")
    vectors = np.vstack([embed(chunks[i:i + 100]) for i in range(0, len(chunks), 100)])  
    return chunks, sources, vectors

def answer(index, question):        
    chunks, sources, vectors = index
    scores = vectors @ embed([question])[0]              
    top = np.argsort(scores)[::-1][:4]                  
    context = "\n\n".join(chunks[i] for i in top)
    reply = llm(f"Answer only from this context. If not there, say you don't know.\n{context}\nQ: {question}")
    return reply, sorted({sources[i] for i in top})