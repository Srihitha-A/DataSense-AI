# DataSense AI
Ask questions about CSV data (text-to-SQL with self-correction) and PDFs (RAG with page sources).

## Run
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key      # Windows: $env:GEMINI_API_KEY="your_key"
    streamlit run app.py                # UI
    uvicorn api:app                     # API
    python eval.py                      # accuracy (needs superstore.csv)

## Design
CSV -> DuckDB -> LLM writes SQL -> SELECT-only check -> retry on error -> table/chart.
PDF -> chunks -> Gemini embeddings -> cosine similarity (top 4) -> LLM answer with sources.