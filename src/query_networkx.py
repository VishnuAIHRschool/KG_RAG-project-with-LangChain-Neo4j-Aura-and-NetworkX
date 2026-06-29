import pickle


def load_networkx_graph(path: str = "outputs/kg_networkx.pkl"):
    with open(path, "rb") as file:
        return pickle.load(file)


def show_graph_summary():
    graph = load_networkx_graph()

    print("NetworkX Graph Summary")
    print("----------------------")
    print(f"Nodes: {graph.number_of_nodes()}")
    print(f"Edges: {graph.number_of_edges()}")

    print("\nNodes:")
    for node, data in graph.nodes(data=True):
        print(node, data)

    print("\nRelationships:")
    for source, target, data in graph.edges(data=True):
        print(f"{source} -[{data.get('type')}]-> {target}")


if __name__ == "__main__":
    show_graph_summary()