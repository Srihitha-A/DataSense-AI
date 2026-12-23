# Python base image
FROM python:3.12-slim
# working folder
WORKDIR /app
# libraries install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# code copy 
COPY *.py .
# app start
CMD ["streamlit","run","app.py","--server.address=0.0.0.0","--server.port=8501"]
