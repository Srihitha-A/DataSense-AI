import streamlit as st             
import pandas as pd                
from core import load_csv, ask     
from rag import build_index, answer  

st.title("DataSense AI")   
@st.cache_resource            
def get_index(pdf):
    return build_index(pdf)        
data_tab, doc_tab = st.tabs(["Data (CSV)", "Docs (PDF)"])  

with data_tab:                     
    f = st.file_uploader("CSV", type="csv")   
    q = st.text_input("Data question")       
    if f and q:                             
        try:
            sql, result, n = ask(load_csv(f), q)   
            st.code(sql, language="sql")      
            st.caption(f"Attempts: {n}")      
            st.dataframe(result)              
            if result.shape[1] == 2 and len(result) > 1 and pd.api.types.is_numeric_dtype(result.iloc[:, 1]):
                st.bar_chart(result, x=result.columns[0], y=result.columns[1]) 
        except Exception as e:
            st.error(str(e))                  

with doc_tab:                     
    pdf = st.file_uploader("PDF", type="pdf") 
    dq = st.text_input("Document question")  
    if pdf and dq:
        try:
            reply, sources = answer(get_index(pdf), dq) 
            st.write(reply)                   
            st.caption("Sources: " + "; ".join(sources))   
        except Exception as e:
            st.error(str(e))
