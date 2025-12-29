import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from tinydb import TinyDB, Query
import uuid
import os

class MemoryStore:
    def __init__(self, data_path="data"):
        self.data_path = data_path
        os.makedirs(self.data_path, exist_ok=True)

        self.db_path = os.path.join(self.data_path, "db.json")
        self.index_path = os.path.join(self.data_path, "index.faiss")

        self.db = TinyDB(self.db_path)
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.dimension = self.model.get_sentence_embedding_dimension()

        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)
        else:
            self.index = faiss.IndexIDMap(faiss.IndexFlatL2(self.dimension))

    def add_memory(self, content: str, metadata: dict) -> str:
        memory_id = str(uuid.uuid4())
        embedding = self.model.encode([content])
        
        doc_id = self.db.insert({
            "id": memory_id,
            "content": content,
            "metadata": metadata
        })
        
        self.index.add_with_ids(embedding, np.array([doc_id]))
        self._save_index()
        return memory_id

    def search_memory(self, query: str, top_k: int = 5) -> list:
        query_embedding = self.model.encode([query])
        _, doc_ids = self.index.search(query_embedding, top_k)
        
        results = []
        for doc_id in doc_ids[0]:
            if doc_id != -1:
                results.append(self.db.get(doc_id=doc_id))
        return results

    def get_all_memories(self) -> list:
        return self.db.all()

    def delete_memory(self, memory_id: str) -> bool:
        Memory = Query()
        doc = self.db.get(Memory.id == memory_id)
        if doc:
            self.index.remove_ids(np.array([doc.doc_id]))
            self.db.remove(doc_ids=[doc.doc_id])
            self._save_index()
            return True
        return False

    def _save_index(self):
        faiss.write_index(self.index, self.index_path)
