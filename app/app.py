from flask import Flask, request, jsonify
from opensearch_script import search_docs

app = Flask(__name__)

@app.route('/search')
def search():
    keyword = request.args.get('q', '')
    content_type = request.args.get('type', '')
    results = search_docs(keyword, content_type)
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
