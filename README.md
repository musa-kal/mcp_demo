# MCP Demo - SQL Database Query Agent

A demonstration project showing how to interact with SQL databases using Google's Generative AI (Gemini) through LangChain. This project includes two implementations: one using basic tools with the Gemini API, and another using LangChain's built-in SQL agent framework.

## Project Overview

This repository demonstrates the integration of Large Language Models (LLMs) with SQL databases, allowing natural language queries to be converted into SQL statements. Users can ask questions about database contents in plain English, and the AI agent will execute appropriate SQL queries and return results.

## Files

- **`mcp_demo.py`** - Direct implementation using Google Generative AI with custom SQL tools (list_tables, describe_table, execute_sql)
- **`mcp_demo_langchain.py`** - LangChain implementation using the built-in SQLDatabaseToolkit and SQL agent framework
- **`demo_db.py`** - Database initialization script that creates a sample `products` table with demo data
- **`requirements.txt`** - Python dependencies

## Prerequisites

- Python 3.8+
- Google API Key (for Gemini access)
- SQLite3 (included with Python)

## Setup

1. **Clone or download the repository**
   ```bash
   cd mcp_demo
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your Google API Key**
   - Create a `.env` file in the project root:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```
   - Or set it as an environment variable in your system

5. **Create the demo database**
   ```bash
   python demo_db.py
   ```
   This will create `my_data.db` with sample product data.

## Usage

### Option 1: LangChain SQL Agent (Recommended)
```bash
python mcp_demo_langchain.py
```
- Interactive prompt allows you to ask questions about the database
- Type `QUIT` to exit
- The agent automatically handles SQL query generation and execution

Example questions:
- "What products are in the Electronics category?"
- "Show me all items with stock quantity less than 20"
- "What is the most expensive product?"

### Option 2: Direct Gemini Implementation
```bash
python mcp_demo.py
```
- Similar interactive interface
- Uses direct tool calling with the Gemini API
- More control over the SQL execution process

## Key Features

- **Natural Language Interface** - Ask questions in plain English
- **Automatic SQL Generation** - The AI converts questions to SQL queries
- **Safety Controls** - READ-ONLY queries only (DELETE, INSERT, UPDATE, DROP are blocked)
- **Database Introspection** - Automatically discovers and describes tables
- **Two Implementation Approaches**:
  - Direct API calls for fine-grained control
  - LangChain framework for higher-level abstractions

## Database Schema

The demo database includes a `products` table:

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | TEXT | Product name |
| category | TEXT | Product category |
| price | REAL | Product price |
| stock_quantity | INTEGER | Available stock |

## Technologies Used

- **Google Generative AI (Gemini)** - LLM for natural language understanding
- **LangChain** - Framework for building LLM applications
- **SQLite** - Lightweight SQL database
- **Python** - Programming language

## Safety Considerations

The implementation includes basic safety checks:
- Only SELECT queries are permitted
- Forbidden keywords (DROP, DELETE, UPDATE, INSERT) are blocked
- Database changes are prevented through read-only access patterns

## License

This project is for educational and demonstration purposes.
