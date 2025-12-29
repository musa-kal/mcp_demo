import os
from dotenv import load_dotenv
import google.generativeai as genai
import sqlite3

# Load environment variables from .env (if present)
load_dotenv(override=True)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

DB = 'my_data.db'

# Configure the google generative ai client with the API key
genai.configure(api_key=GOOGLE_API_KEY)

def list_tables():
    """Returns a list of all table names in the database."""
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        return [row[0] for row in cursor.fetchall()]

def describe_table(table_name: str):
    """Returns the column names and types for a given table."""
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()
        # Use PRAGMA for SQLite to get column info
        cursor.execute(f"PRAGMA table_info({table_name});")
        return cursor.fetchall()

def execute_sql(query: str):
    """Executes a SQL query and returns the raw results."""
    # Simple safety check
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT"]
    if any(word in query.upper() for word in forbidden):
        return "Error: Only SELECT queries are allowed."
    
    with sqlite3.connect(DB) as conn:
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            return f"Error: {str(e)}"

# --- STEP 2: SETUP GEMINI ---

# List of tools available to the model
db_tools = [list_tables, describe_table, execute_sql]

model = genai.GenerativeModel(
    model_name='gemini-2.5-flash',
    tools=db_tools,
    system_instruction=(
        "You are a data analyst. You have access to a SQL database. "
        "Before answering questions, explore the database schema using the provided tools. "
        "Always verify table and column names before writing a final query."
    )
)

# Start a chat with automatic tool calling enabled
chat = model.start_chat(enable_automatic_function_calling=True)

# --- STEP 3: chat ---
while True:
    question = input(">>> input [QUIT] to STOP\nwhat do you want?\n")

    if question == "QUIT":
        break

    response = chat.send_message(question)

    print(f"Question: {question}")
    print(f"Answer: {response.text}")

    input(">>> PRESS [ENTER] to continue")

print("alright bye!")
