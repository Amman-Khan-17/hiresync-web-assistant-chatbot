from flask import Flask, request, jsonify
from app.rag import answer_query
from app.ingest import build_vector_store

app = Flask(__name__)

# Ensure vector store is ready
build_vector_store()

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    query = data.get("query")

    if not query:
        return jsonify({"error": "Missing 'query' field"}), 400

    try:
        answer = answer_query(query)
        return jsonify({"query": query, "answer": answer})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "HireSync RAG Chatbot API is running!"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
