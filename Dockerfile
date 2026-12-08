# CKD guideline assistant — Streamlit demo of the four systems (B1-B4).
# The LLM runs in the separate Ollama container (docker-compose.yml).
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HOME=/models/hf \
    OLLAMA_HOST=http://ollama:11434 \
    LLM_MODEL=qwen2.5:7b

WORKDIR /app

# CPU build of torch: only the embedding model runs here (small), the LLM runs in Ollama
COPY docker/requirements-app.txt docker/requirements-app.txt
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu \
 && pip install -r docker/requirements-app.txt

COPY src/ src/
COPY .streamlit/ .streamlit/
COPY data/processed/ data/processed/
COPY data/index/ data/index/
COPY docker/ docker/

# load graph + index and bake the embedding model into the image
RUN python docker/warm_models.py

RUN useradd --create-home appuser && chown -R appuser /app /models
USER appuser

EXPOSE 8501
HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" || exit 1

CMD ["streamlit", "run", "src/demo/streamlit_app.py", \
     "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true", \
     "--browser.gatherUsageStats=false"]
