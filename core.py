import duckdb                      
import pandas as pd               
from google import genai           
import time  

MODEL = "gemini-3.8-flash"         
client = None                      

def llm(prompt):                 
    global client
    client = client or genai.Client()
    models = [MODEL, "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"] 
    for i, m in enumerate(models):             
        try:
            return client.models.generate_content(model=m, contents=prompt).text.strip()
        except Exception as e:
            if "503" not in str(e) or i == len(models) - 1:  
                raise                         
            time.sleep(3)                      

def load_csv(file):                
    try:                          
        df = pd.read_csv(file)
    except UnicodeDecodeError:     
        if hasattr(file, "seek"):  
            file.seek(0)           
        df = pd.read_csv(file, encoding="latin-1")
    con = duckdb.connect()         
    con.register("data", df)      
    con.execute("SET enable_external_access = false")  
    return con

def run_select(con, sql):          
    s = duckdb.extract_statements(sql)   
    if len(s) != 1 or s[0].type != duckdb.StatementType.SELECT: 
        raise ValueError("Only one SELECT query allowed")
    return con.execute(sql).df()   

def ask(con, question, tries=3):   
    schema = con.execute("DESCRIBE data").df()[["column_name", "column_type"]].to_string(index=False)  
    error = ""                   
    for attempt in range(1, tries + 1):  
        sql = llm(f'DuckDB SQL. Table "data". Columns:\n{schema}\nQuote column names. '
                  f"Return one SELECT only, no markdown.\nQuestion: {question}\n{error}")
        sql = sql.replace("```sql", "").replace("```", "").strip() 
        try:
            return sql, run_select(con, sql), attempt  
        except Exception as e:     
            error = f"Previous SQL: {sql}\nError: {e}\nFix it."
    raise RuntimeError(error)      
