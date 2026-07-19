from chroma_db import retrieve_context
from web_search import search_sports_news
from llm import get_llm
from quiz_generator import quiz_prompt_template, quiz_parser
import random

def generate_quiz_chain(sport: str, difficulty: str):
    """
    Executes the RAG pipeline to generate a sports quiz.
    Retrieves from ChromaDB, searches Web, and passes to LLM.
    """
    print(f"Generating quiz for {sport} ({difficulty})")
    
    # 1. Retrieve knowledge from ChromaDB
    chroma_results = retrieve_context(sport, k=5)
    
    # Shuffle retrieved context slightly to help prevent duplicates on regeneration
    random.shuffle(chroma_results)
    db_context = "\n".join(chroma_results)
    
    # 2. Retrieve latest news from Web Search
    web_context = search_sports_news(sport)
    
    # Combine Context
    full_context = f"--- DATABASE FACTS ---\n{db_context}\n\n--- LATEST WEB FACTS ---\n{web_context}"
    print(f"Combined Context Length: {len(full_context)}")

    # 3. Get LLM and run chain
    llm = get_llm()
    chain = quiz_prompt_template | llm | quiz_parser
    
    # 4. Invoke the chain
    result = chain.invoke({
        "sport": sport,
        "difficulty": difficulty,
        "context": full_context
    })
    
    return result
