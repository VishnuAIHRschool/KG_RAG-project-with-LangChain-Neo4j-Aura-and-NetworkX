import os
from dotenv import load_dotenv

# Force Python to read the latest .env values
load_dotenv(override=True)


# -----------------------------
# OpenAI Configuration
# -----------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


# -----------------------------
# Neo4j Configuration
# -----------------------------
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")


# -----------------------------
# Validation
# -----------------------------
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing in .env file.")

if not NEO4J_URI:
    raise ValueError("NEO4J_URI is missing in .env file.")

if not NEO4J_USERNAME:
    raise ValueError("NEO4J_USERNAME is missing in .env file.")

if not NEO4J_PASSWORD:
    raise ValueError("NEO4J_PASSWORD is missing in .env file.")


# -----------------------------
# Safe Debug Helper
# -----------------------------
def show_config_status():
    masked_openai_key = (
        OPENAI_API_KEY[:10] + "..." + OPENAI_API_KEY[-6:]
        if OPENAI_API_KEY
        else "Missing"
    )

    masked_neo4j_password = (
        NEO4J_PASSWORD[:3] + "..." + NEO4J_PASSWORD[-3:]
        if NEO4J_PASSWORD
        else "Missing"
    )

    print("Configuration Loaded Successfully")
    print("--------------------------------")
    print(f"OpenAI Model       : {OPENAI_MODEL}")
    print(f"OpenAI API Key     : {masked_openai_key}")
    print(f"Neo4j URI          : {NEO4J_URI}")
    print(f"Neo4j Username     : {NEO4J_USERNAME}")
    print(f"Neo4j Password     : {masked_neo4j_password}")
    print(f"Neo4j Database     : {NEO4J_DATABASE}")