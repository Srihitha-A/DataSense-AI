from fastapi import FastAPI, UploadFile, Form   
from core import load_csv, ask

app = FastAPI()                   

@app.post("/ask")                 
def ask_api(file: UploadFile, question: str = Form()):   
    sql, result, n = ask(load_csv(file.file), question) 
    return {"sql": sql, "attempts": n, "rows": result.head(100).astype(str).to_dict("records")}  
