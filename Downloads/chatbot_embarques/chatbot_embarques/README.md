
# EmbarquéBot — Assistant Systèmes Embarqués

## Démarrer
```bash
pip install flask google-generativeai langchain-google-genai langchain-community langchain-huggingface sentence-transformers pymupdf chromadb
export GEMINI_API_KEY=VotreCleAPI
python app.py
```
Ouvrir: http://localhost:5002

## Notes
- Base de connaissance: `base_embarques.pdf` (modifiez et redémarrez pour réindexer).
- Index vectoriel persistant: `chroma_db_embarques/`.
- UI: `templates/index.html`.
