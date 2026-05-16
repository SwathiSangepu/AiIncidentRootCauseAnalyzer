import chromadb

client = chromadb.Client()

collection = client.create_collection("incidents")

collection.add(
    documents=[
        "Redis outages caused payment failures",
        "Database pool exhaustion caused service downtime",
        "Kafka broker failures caused event processing delays"
    ],
    ids=["1", "2", "3"]
)

def search_context(query):

    result = collection.query(
        query_texts=[query],
        n_results=1
    )

    return result["documents"][0][0]