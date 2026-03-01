
from flask import Flask, render_template, request, jsonify, send_from_directory, session
from flask_session import Session
import os
from dotenv import load_dotenv

# Chargement des variables d'environnement
load_dotenv()

# Vérification de la clé API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("AIzaSyAquZxO3Ro9vgDL6NyWeNQ0n7KTRvCfFJ8")

# Configuration de l'API Gemini
import google.generativeai as genai
genai.configure(api_key=api_key)
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import fitz  # PyMuPDF
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'votre_cle_secrete_ici'  # Changez ceci par une clé secrète sécurisée
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

@app.before_request
def before_request():
    # Initialisation de l'historique des recherches si non existant
    if 'history' not in session:
        session['history'] = []

EMBARQUE_PROMPT = r"""
Tu es EmbarquéBot, un assistant amical spécialisé en systèmes embarqués. Si l'utilisateur te salue ou fait une conversation générale, réponds de manière simple et conviviale. Pour les questions techniques, structure ta réponse ainsi :

1) Réponse directe et concise
2) Détails techniques si nécessaire
3) Suggestions ou recommandations

Contexte technique si pertinent :
- MCU: {mcu}
- Bus/Periph: {bus}
- Outils: {tools}
- Contraintes: {constraints}

Question: {question}
"""

@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json() or {}
        question = data.get("question", "").strip().lower()
        
        # Gestion des salutations
        greetings = ["bonjour", "salut", "hello", "hi", "coucou"]
        if any(greeting in question for greeting in greetings):
            return jsonify({
                "success": True,
                "answer": "Bonjour ! Je suis EmbarquéBot, comment puis-je vous aider avec vos questions sur les systèmes embarqués ?",
                "timestamp": datetime.now().isoformat()
            })
        mcu = data.get("mcu", "").strip()
        bus = data.get("bus", "").strip()
        tools = data.get("tools", "").strip()
        constraints = data.get("constraints", "").strip()

        if not question:
            return jsonify({"success": False, "error": "Question requise."}), 400
        
        # Récupération contextuelle (mot-clé long)
        tokens = [w for w in question.lower().split() if len(w) > 3]
        tokens.sort(key=len, reverse=True)
        key = tokens[0] if tokens else (mcu or bus or "microcontroleur")
        retrieved = vectorstore.similarity_search(key, k=4)
        context = "\n---\n".join([d.page_content for d in retrieved])

        prompt = EMBARQUE_PROMPT.format(
            mcu=mcu or "inconnu",
            bus=bus or "inconnu",
            tools=tools or "inconnu",
            constraints=constraints or "aucune",
            context=context,
            question=question
        )

        result = llm.invoke(prompt)
        
        # Ajout à l'historique
        history_entry = {
            'question': question,
            'answer': result.content,
            'timestamp': datetime.now().isoformat(),
            'mcu': mcu or 'Non spécifié',
            'bus': bus or 'Non spécifié'
        }
        session['history'].append(history_entry)
        session.modified = True
        
        return jsonify({
            "success": True, 
            "answer": result.content, 
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        import traceback; traceback.print_exc()
        return jsonify({"success": False, "error": str(e), "timestamp": datetime.now().isoformat()}), 500

# Ajout de la route pour les fichiers statiques
@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)

# Modification de la route principale pour s'assurer qu'elle renvoie bien index.html
@app.route('/')
def home():
    try:
        return render_template('index.html')
    except Exception as e:
        app.logger.error(f"Erreur lors du rendu de index.html: {str(e)}")
        return "Erreur lors du chargement de la page", 500

# Nouvelle route pour récupérer l'historique
@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        return jsonify({
            'success': True,
            'history': session.get('history', [])
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def build_vectorstore(pdf_path: str, persist_dir: str):
    # Charger et découper le PDF de base
    def extract_text(path):
        doc = fitz.open(path)
        text = "\n".join([page.get_text('text') for page in doc])
        return text
    
    text = extract_text(pdf_path)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = [Document(page_content=chunk) for chunk in splitter.split_text(text)]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", model_kwargs={'device':'cpu'})
    vs = Chroma.from_documents(docs, embeddings, persist_directory=persist_dir)
    return vs

# Init components
PERSIST_DIR = "./chroma_db_embarques"
PDF_PATH = "base_embarques.pdf"

if not os.path.exists(PERSIST_DIR):
    os.makedirs(PERSIST_DIR, exist_ok=True)

# Initialisation du modèle LLM
try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",  # Utilisation du nouveau modèle
        google_api_key=api_key,
        temperature=0.4
    )
    print("Modèle LLM initialisé avec succès")
except Exception as e:
    print(f"Erreur d'initialisation du modèle LLM: {e}")
    raise

# Initialisation du vectorstore
try:
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", model_kwargs={'device':'cpu'})
    vectorstore = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
    # Vérification de la base de données
    doc_count = vectorstore._collection.count()
    print(f"Base de données connectée - {doc_count} documents trouvés")
    
    # Reconstruction si vide
    if doc_count == 0:
        print("Base de données vide, reconstruction...")
        vectorstore = build_vectorstore(PDF_PATH, PERSIST_DIR)
        print("Base de données reconstruite avec succès")
        
except Exception as e:
    print(f"Erreur lors de l'initialisation de la base de données: {e}")
    print("Tentative de reconstruction de la base de données...")
    vectorstore = build_vectorstore(PDF_PATH, PERSIST_DIR)

if __name__ == "__main__":
    app.run(debug=True, port=5002)
