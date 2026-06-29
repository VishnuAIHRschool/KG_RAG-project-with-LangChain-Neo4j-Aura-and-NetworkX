from langchain_openai import ChatOpenAI
from langchain_experimental.graph_transformers import LLMGraphTransformer

from src.config import OPENAI_MODEL


ALLOWED_NODES = [
    "Person",
    "Organization",
    "Technology",
    "Project",
    "Process",
    "Concept",
    "Tool",
    "Role",
    "BusinessFunction"
]

ALLOWED_RELATIONSHIPS = [
    "FOUNDED",
    "BUILDS",
    "USES",
    "FOCUSES_ON",
    "HELPS",
    "PART_OF",
    "RELATED_TO",
    "AUTOMATES",
    "SUPPORTS"
]


def extract_graph_documents(chunks):
    llm = ChatOpenAI(
        model=OPENAI_MODEL,
        temperature=0
    )

    transformer = LLMGraphTransformer(
        llm=llm,
        allowed_nodes=ALLOWED_NODES,
        allowed_relationships=ALLOWED_RELATIONSHIPS,
        node_properties=True,
        relationship_properties=True
    )

    graph_documents = transformer.convert_to_graph_documents(chunks)

    total_nodes = sum(len(doc.nodes) for doc in graph_documents)
    total_relationships = sum(len(doc.relationships) for doc in graph_documents)

    print(f"Extracted {total_nodes} nodes.")
    print(f"Extracted {total_relationships} relationships.")

    return graph_documents