from langchain_neo4j import Neo4jGraph

from src.config import (
    NEO4J_URI,
    NEO4J_USERNAME,
    NEO4J_PASSWORD,
    NEO4J_DATABASE,
)


def get_neo4j_graph():
    graph = Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USERNAME,
        password=NEO4J_PASSWORD,
        database=NEO4J_DATABASE,
        enhanced_schema=True,
    )
    return graph


def store_in_neo4j(graph_documents):
    graph = get_neo4j_graph()

    graph.add_graph_documents(
        graph_documents,
        include_source=True,
        baseEntityLabel=True,
    )

    graph.refresh_schema()

    print("Graph stored successfully in Neo4j.")
    print("Current Neo4j schema:")
    print(graph.schema)

    return graph