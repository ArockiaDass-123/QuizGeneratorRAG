# AI-Powered Sports Quiz Generation Agent

An intelligent web application that generates dynamic, factually accurate sports quizzes using Retrieval-Augmented Generation (RAG). It combines local vector search via ChromaDB and live web search to ensure quizzes are fresh, accurate, and free from hallucinations.

## 🌟 Features

- **Dynamic Quiz Generation**: Generates 4-5 unique MCQs based on sport and difficulty.
- **RAG Architecture**: Uses ChromaDB for fast semantic search of a local knowledge base.
- **Live Web Search Fallback**: Integrates DuckDuckGo (or Tavily) to fetch the latest sports news/records.
- **Anti-Hallucination**: LLM is strictly instructed to answer only from retrieved context.
- **Modern UI**: Sleek, dark-mode responsive dashboard built with React and TailwindCSS.

## 🏗️ Architecture

1. **User Request**: User selects a sport and difficulty on the React frontend.
2. **Context Retrieval**: FastAPI backend queries ChromaDB for top-k relevant facts.
3. **Web Search**: Backend queries a live search API for the latest news on that sport.
4. **LLM Generation**: LangChain merges context and instructs the LLM (Gemini/OpenAI) to generate the JSON quiz.
5. **Response**: Frontend displays interactive quiz cards.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- An API Key for Gemini (`GOOGLE_API_KEY`) or OpenAI (`OPENAI_API_KEY`).

### Backend Setup

1. Navigate to the backend folder:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables:
   Copy `.env.example` to `.env` and add your API keys.
   ```bash
   cp .env.example .env
   ```
4. Run the API (this will also initialize the ChromaDB on first run):
   ```bash
   python app.py
   ```
   The API will run at `http://localhost:8000`.

### Frontend Setup

1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   The UI will run at `http://localhost:5173`.

## 📁 Folder Structure

```
├── backend/
│   ├── app.py                 # FastAPI entry point
│   ├── routes.py              # API Endpoints
│   ├── rag.py                 # RAG orchestration chain
│   ├── chroma_db.py           # VectorDB setup and search
│   ├── web_search.py          # Live web search integration
│   ├── llm.py                 # LLM initialization
│   ├── quiz_generator.py      # Prompt engineering & JSON parsing
│   ├── config.py              # Environment configuration
│   └── data/                  # Initial JSON sports data
└── frontend/
    ├── src/
    │   ├── components/        # React UI components
    │   ├── services/          # API Axios calls
    │   ├── App.jsx            # Main view
    │   └── index.css          # Tailwind config
    └── package.json
```

## 🔮 Future Improvements

- Add user authentication to track high scores.
- Expand the local ChromaDB dataset to thousands of facts.
- Add real-time timer for quiz taking.

## License

MIT
