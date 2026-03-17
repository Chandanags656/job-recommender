from flask import Flask, request, jsonify, render_template
from backend.database import JobDatabase
from backend.embedding import EmbeddingModel

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")

db = JobDatabase()
embedder = EmbeddingModel()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    data = request.json
    text = data.get("text", "")

    embedding = embedder.embed_text(text[:2000])
    results = db.search_jobs(embedding)

    output = []
    if results and results.documents:
        for doc, meta in zip(results.documents[0], results.metadatas[0]):
            output.append({
                "title": meta.get("title", "Job"),
                "description": doc
            })

    return jsonify(output)

if __name__ == "__main__":
    app.run(debug=True)
