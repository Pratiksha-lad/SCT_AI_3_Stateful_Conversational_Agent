
# SCT_AI_3 – Stateful Conversational Agent with Persistent Memory

## Project Overview
This project is an AI-powered conversational assistant that maintains conversation history and recalls important user information across separate sessions.

## Key Features
- Short-term conversation memory using LangGraph SQLite checkpointing.
- Long-term semantic memory using ChromaDB.
- User preference recall across sessions.
- AI-powered responses using Groq.
- Interactive Streamlit chatbot interface.
- Conversation history and memory logs.

## Technologies Used
- Python 3.12
- LangGraph
- LangChain Groq
- SQLite
- ChromaDB
- Sentence Transformers
- Streamlit

## Project Structure
- memory/ – Short-term and long-term memory modules.
- database/ – SQLite database.
- utils/ – Helper functions.
- outputs/ – Project outputs.
- app.py – Streamlit application.
- workflow.py – LangGraph chatbot workflow.
- config.py – Project configuration.

## How to Run

1. Create and activate a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Add your Groq API key to the .env file.
4. Run the application:

   streamlit run app.py

## Developed As
SkillCraft Technology – AI/ML Internship Task 03
