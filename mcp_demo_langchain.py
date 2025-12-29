import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit

# 1. Setup Gemini
load_dotenv(override=True)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# 2. Connect to your SQLite database
db = SQLDatabase.from_uri("sqlite:///my_data.db")

# 3. Create the SQL Toolkit and Agent
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True, # This lets you see the "thought process" in the console
    agent_type="tool-calling", # Modern agent type optimized for Gemini
)

# 4. Ask a question

while True:
    question = input(">>> input [QUIT] to STOP\nwhat do you want?\n")

    if question == "QUIT":
        break

    response = agent_executor.invoke({"input": question})

    print(f"\nFinal Answer: {response['output'][0]['text']}")

    input(">>> PRESS [ENTER] to continue")


print("alright bye!")