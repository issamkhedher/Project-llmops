# MultiDocChat

MultiDocChat est une application de RAG (Retrieval-Augmented Generation) permettant de discuter avec plusieurs documents simultanément.

## 🛠 Tech Stack

* **Backend :** [FastAPI](https://fastapi.tiangolo.com/) (Python)
* **LLM Orchestration :** [LangChain](https://www.langchain.com/)
* **Vector Database :** [FAISS](https://github.com/facebookresearch/faiss) (Facebook AI Similarity Search)
* **Embeddings :** [Hugging Face](https://huggingface.co/)
* **ASGI Server :** [Uvicorn](https://www.uvicorn.org/)
* **Containerization :** [Docker](https://www.docker.com/)
* **Container Registry :** [Amazon ECR](https://docs.aws.amazon.com/ecr/)
* **Container Orchestration :** [Amazon ECS](https://docs.aws.amazon.com/ecs/)

---

## Fonctionnement

* **Upload :** Les fichiers sont envoyés dans `data/<session_id>/`, découpés en chunks (split), transformés en vecteurs (embeddings) et sauvegardés dans une base de données vectorielle FAISS localisée dans `faiss_index/<session_id>/`.
* **Chat :** À chaque requête, le système charge l'index FAISS spécifique au `session_id` pour récupérer (Retrieval) le contexte et générer une réponse.
* **Sessions :** * **Serveur :** L'historique est stocké en mémoire par session.
    * **Navigateur :** Le `session_id` est conservé dans le `localStorage` pour maintenir la conversation.

---

## 💻 Installation en local

bash
```1. 
pip install -r requirements.txt
uvicorn main:app --reload
open http://localhost:8000/
```
