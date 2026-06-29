from src.load_documents import load_and_split_documents
from src.extract_graph import extract_graph_documents
from src.store_neo4j import store_in_neo4j
from src.store_networkx import store_in_networkx


def main():
    print("Starting Knowledge Graph RAG Pipeline...")

    chunks = load_and_split_documents("data")

    graph_documents = extract_graph_documents(chunks)

    store_in_neo4j(graph_documents)

    store_in_networkx(graph_documents)

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    main()