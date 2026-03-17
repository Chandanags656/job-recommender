import numpy as np
import json
import os

DB_FILE = "job_db.json"

class JobDatabase:
    def __init__(self):
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r") as f:
                self.index = json.load(f)
        else:
            self.index = []

    def insert_jobs(self, ids, texts, embeddings, metadatas):
        for i in range(len(ids)):
            self.index.append({
                "id": ids[i],
                "vector": embeddings[i],
                "meta": {**metadatas[i], "text": texts[i]}
            })

        with open(DB_FILE, "w") as f:
            json.dump(self.index, f)

    def search_jobs(self, query_embedding, n_results=3):
        results = []
        for item in self.index:
            score = np.dot(query_embedding, item["vector"])
            results.append((score, item))

        results.sort(reverse=True, key=lambda x: x[0])

        docs = []
        metas = []
        for r in results[:n_results]:
            meta = r[1]["meta"]
            docs.append(meta.get("text", ""))
            metas.append(meta)

        class Mock:
            def __init__(self, docs, metas):
                self.documents = [docs]
                self.metadatas = [metas]

        return Mock(docs, metas)
