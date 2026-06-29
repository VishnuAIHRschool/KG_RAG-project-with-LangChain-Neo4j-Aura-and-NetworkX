import pickle
import networkx as nx


def store_in_networkx(graph_documents, output_path: str = "outputs/kg_networkx.pkl"):
    graph = nx.MultiDiGraph()

    for graph_doc in graph_documents:
        for node in graph_doc.nodes:
            graph.add_node(
                node.id,
                type=node.type,
                **(node.properties or {})
            )

        for rel in graph_doc.relationships:
            graph.add_edge(
                rel.source.id,
                rel.target.id,
                type=rel.type,
                **(rel.properties or {})
            )

    with open(output_path, "wb") as file:
        pickle.dump(graph, file)

    print(f"NetworkX graph saved to {output_path}")
    print(f"NetworkX nodes: {graph.number_of_nodes()}")
    print(f"NetworkX edges: {graph.number_of_edges()}")

    return graph