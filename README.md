# Knowledge Graph RAG using LangChain, OpenAI, Neo4j Aura, and NetworkX

This project is a **Knowledge Graph RAG pipeline** built using Python, LangChain, OpenAI, Neo4j Aura, and NetworkX.

The system reads documents, splits them into chunks, extracts entities and relationships using an LLM, stores the extracted knowledge as a graph in Neo4j Aura, saves a local graph copy using NetworkX, and allows users to ask natural-language questions from the graph.

---

## Project Objective

The goal of this project is to convert unstructured documents into a structured Knowledge Graph and use that graph for question answering.

Instead of only retrieving text chunks like normal RAG, this project retrieves connected facts and relationships.

Example:

```text
Input text:
Vishnu is building VK AI HR Studio using LangChain and Neo4j.

Knowledge Graph:
(Vishnu) -BUILDS-> (VK AI HR Studio)
(VK AI HR Studio) -USES-> (LangChain)
(VK AI HR Studio) -USES-> (Neo4j)
```

---

## What is Knowledge Graph RAG?

**RAG** means **Retrieval Augmented Generation**.

Normal RAG retrieves similar text chunks from documents.

Knowledge Graph RAG retrieves structured relationships between entities.

### Normal RAG

```text
Question -> Search similar text chunks -> Generate answer
```

### Knowledge Graph RAG

```text
Question -> Search connected entities and relationships -> Generate answer
```

This makes the answer more structured, explainable, and context-aware.

---

## Project Pipeline

```text
Documents
   ↓
Document Loader
   ↓
Text Splitter
   ↓
Entity Extraction using LLM
   ↓
Relationship Extraction using LLM
   ↓
Graph Document Creation
   ↓
Store in Neo4j Aura
   ↓
Store in NetworkX
   ↓
Graph Query / Cypher QA
   ↓
Final Answer
```

---

## Tech Stack

| Tool               | Purpose                                                    |
| ------------------ | ---------------------------------------------------------- |
| Python             | Main programming language                                  |
| LangChain          | LLM application framework                                  |
| OpenAI             | LLM for entity extraction, relationship extraction, and QA |
| Neo4j Aura         | Cloud graph database                                       |
| NetworkX           | Local Python graph library                                 |
| Cypher             | Query language for Neo4j                                   |
| python-dotenv      | Loads secret keys from `.env`                              |
| PyPDF / TextLoader | Loads documents                                            |

---

## Folder Structure

```text
KG-RAG-LangChain/
│
├── data/
│   └── sample.txt
│
├── outputs/
│   └── kg_networkx.pkl
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── load_documents.py
│   ├── extract_graph.py
│   ├── store_neo4j.py
│   ├── store_networkx.py
│   ├── query_neo4j.py
│   ├── query_networkx.py
│   └── pipeline.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## File Explanation

| File                | Purpose                                                           |
| ------------------- | ----------------------------------------------------------------- |
| `config.py`         | Reads OpenAI and Neo4j settings from `.env`                       |
| `load_documents.py` | Loads `.txt`, `.md`, and `.pdf` files and splits them into chunks |
| `extract_graph.py`  | Extracts entities and relationships using `LLMGraphTransformer`   |
| `store_neo4j.py`    | Stores graph data in Neo4j Aura                                   |
| `store_networkx.py` | Stores a local NetworkX graph copy                                |
| `query_neo4j.py`    | Allows natural-language querying from Neo4j graph                 |
| `query_networkx.py` | Prints local graph nodes and relationships                        |
| `pipeline.py`       | Runs the complete pipeline from document loading to graph storage |

---

## Setup Instructions

### 1. Clone the Repository

```powershell
git clone https://github.com/VishnuAIHRschool/KG-RAG-LangChain.git
cd KG-RAG-LangChain
```

---

### 2. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\activate
```

---

### 3. Install Requirements

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini

NEO4J_URI=neo4j+ssc://your-instance.databases.neo4j.io
NEO4J_USERNAME=your_neo4j_username
NEO4J_PASSWORD=your_neo4j_password
NEO4J_DATABASE=your_neo4j_database
```

Do not push `.env` to GitHub.

Use `.env.example` to show the required format without exposing secrets.

---

## Neo4j Aura Setup

This project uses **Neo4j Aura Cloud**.

Steps:

1. Create a Neo4j Aura account.
2. Create a free Aura database instance.
3. Copy the connection URI, username, password, and database name.
4. Add those details to your `.env` file.
5. Open Neo4j Query and run Cypher queries to check your graph.

---

## Sample Input Document

Add your documents inside the `data` folder.

Example `data/sample.txt`:

```text
Vishnu is building VK AI HR Studio. VK AI HR Studio focuses on AI-powered HR automation, HR dashboards, employee lifecycle automation, and Gen AI learning.

LangChain is used for building LLM applications. Neo4j is used as a graph database. NetworkX is used for local graph analysis and visualization.

VK AI HR Studio helps HR leaders reduce manual work by using AI agents, workflow automation, and knowledge-based question answering.
```

---

## Run the Project

### 1. Check Configuration

```powershell
python -c "from src.config import show_config_status; show_config_status()"
```

Expected output:

```text
Configuration Loaded Successfully
OpenAI Model       : gpt-4o-mini
OpenAI API Key     : sk-proj-...xxxxxx
Neo4j URI          : neo4j+ssc://your-instance.databases.neo4j.io
Neo4j Username     : Loaded
Neo4j Password     : Loaded
Neo4j Database     : Loaded
```

---

### 2. Test Neo4j Connection

```powershell
python -c "from src.store_neo4j import get_neo4j_graph; g=get_neo4j_graph(); print(g.query('RETURN 1 AS test'))"
```

Expected output:

```text
[{'test': 1}]
```

---

### 3. Run Full Pipeline

```powershell
python -m src.pipeline
```

This will:

```text
1. Load documents
2. Split documents into chunks
3. Extract entities
4. Extract relationships
5. Store graph in Neo4j Aura
6. Save local NetworkX graph
```

---

### 4. Query the Graph

```powershell
python -m src.query_neo4j
```

Example questions:

```text
What does VK AI HR Studio focus on?
Which technologies are used in this project?
How does VK AI HR Studio help HR leaders?
```

---

### 5. Check NetworkX Graph

```powershell
python -m src.query_networkx
```

This prints local graph nodes and relationships.

---

## Useful Neo4j Cypher Queries

### View Graph

```cypher
MATCH (n)-[r]->(m)
RETURN n, r, m
LIMIT 50
```

### Count Nodes

```cypher
MATCH (n)
RETURN count(n) AS TotalNodes
```

### Count Relationships

```cypher
MATCH ()-[r]->()
RETURN count(r) AS TotalRelationships
```

### View Node Labels

```cypher
MATCH (n)
RETURN labels(n) AS NodeLabels, count(n) AS Count
ORDER BY Count DESC
```

### View Relationship Types

```cypher
MATCH ()-[r]->()
RETURN type(r) AS RelationshipType, count(r) AS Count
ORDER BY Count DESC
```

### View Technology Nodes

```cypher
MATCH (n:Technology)
RETURN n
```

### View All Connected Facts

```cypher
MATCH (n)-[r]->(m)
RETURN labels(n) AS SourceLabel, n.id AS Source, type(r) AS Relationship, labels(m) AS TargetLabel, m.id AS Target
LIMIT 50
```

---

## Current Output

The project successfully created a graph in Neo4j Aura.

Example output:

```text
Nodes: 14
Relationships: 25
```

Node labels created:

```text
Concept
Document
Person
Project
Role
Technology
__Entity__
```

Relationship types created:

```text
BUILDS
FOCUSES_ON
HELPS
MENTIONS
USES
```

---

## Issues Faced and Fixes

| Issue                                     | Fix                                                         |
| ----------------------------------------- | ----------------------------------------------------------- |
| Docker not recognized                     | Used Neo4j Aura instead of Docker                           |
| No module named `src.pipeline`            | Created `pipeline.py` and `__init__.py`                     |
| No module named `langchain_openai`        | Installed required packages                                 |
| OpenAI 401 invalid API key                | Created a fresh valid OpenAI API key                        |
| Neo4j SSL certificate verification failed | Changed `neo4j+s://` to `neo4j+ssc://` for this environment |

---

## Why This Project is Important

This project demonstrates a real-world Graph RAG architecture.

It can be extended for:

* HR policy documents
* Company knowledge bases
* Employee lifecycle documents
* Payroll process documentation
* Project documentation
* Compliance and audit documents
* Business process mapping

---

## Difference Between Normal RAG and This Project

| Normal RAG                      | Knowledge Graph RAG                    |
| ------------------------------- | -------------------------------------- |
| Retrieves text chunks           | Retrieves connected facts              |
| Less structured                 | More structured                        |
| Based on similarity search      | Based on entity relationships          |
| Good for simple Q&A             | Better for complex connected reasoning |
| Harder to explain relationships | Easier to visualize relationships      |

---

## Example Interview Explanation

I built a Knowledge Graph RAG pipeline using Python, LangChain, OpenAI, Neo4j Aura, and NetworkX.

The system loads documents from a data folder, splits them into smaller chunks, extracts entities and relationships using an LLM, and stores them as graph nodes and relationships in Neo4j Aura. I also store a local copy using NetworkX for debugging and graph analysis.

Users can ask natural-language questions, and the system converts those questions into graph queries, retrieves connected facts from Neo4j, and generates an answer based on the graph.

This approach is stronger than normal RAG because it understands relationships between people, projects, technologies, concepts, and business processes.

---

## Future Enhancements

* Add Streamlit user interface
* Add PDF upload from UI
* Add vector search with graph search
* Add hybrid Graph RAG and Vector RAG
* Add graph visualization inside Streamlit
* Add export to CSV or JSON
* Add support for multiple document collections
* Add authentication for users
* Add HR knowledge base use case

---

## Author

**Vishnu Kumar**

GitHub: [VishnuAIHRschool](https://github.com/VishnuAIHRschool)

Project: Knowledge Graph RAG using LangChain, OpenAI, Neo4j Aura, and NetworkX
