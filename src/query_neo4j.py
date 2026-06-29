from langchain_openai import ChatOpenAI
from langchain_neo4j import GraphCypherQAChain

from src.config import OPENAI_MODEL
from src.store_neo4j import get_neo4j_graph


def ask_neo4j(question: str):
    graph = get_neo4j_graph()

    llm = ChatOpenAI(
        model=OPENAI_MODEL,
        temperature=0,
    )

    chain = GraphCypherQAChain.from_llm(
        llm=llm,
        graph=graph,
        verbose=True,
        validate_cypher=True,
        allow_dangerous_requests=True,
    )

    response = chain.invoke({"query": question})
    return response


if __name__ == "__main__":
    question = input("Ask your graph: ")
    result = ask_neo4j(question)

    print("\nAnswer:")
    print(result["result"])