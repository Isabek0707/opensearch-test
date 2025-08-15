from opensearchpy import OpenSearch
import random

# Подключение к OpenSearch
client = OpenSearch("http://localhost:9200")

# Тестовые данные
documents = [
    {"title": "Python Basics", "content": "Introduction to Python programming language for beginners.", "content_type": "tutorial"},
    {"title": "DevOps News", "content": "Latest trends in DevOps and cloud technologies in 2024.", "content_type": "news"},
    {"title": "Docker Guide", "content": "How to use Docker for containerizing applications.", "content_type": "article"},
    {"title": "OpenSearch Report", "content": "Analyzing data with OpenSearch and its features.", "content_type": "report"},
    {"title": "Linux Commands", "content": "Essential Linux commands every developer should know.", "content_type": "tutorial"}
]

# Загрузка данных
for doc in documents:
    client.index(index="documents", body=doc)

# Поиск
def search_docs(keyword, content_type):
    query = {
        "query": {
            "bool": {
                "must": {
                    "multi_match": {
                        "query": keyword,
                        "fields": ["title", "content"]
                    }
                },
                "filter": {"term": {"content_type": content_type}}
            }
        }
    }
    response = client.search(index="documents", body=query)
    return [{
        "title": hit["_source"]["title"],
        "snippet": hit["_source"]["content"][:50] + "..."
    } for hit in response["hits"]["hits"]]

# Пример вызова
print(search_docs("Python", "tutorial"))
