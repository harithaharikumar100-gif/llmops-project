# LLMOps Project

LLMOps is a FastAPI-based project that integrates large language model (LLM) capabilities with logging, evaluation, and database storage. It allows users to send messages to a Groq-powered LLM, evaluates the responses, logs interactions, and saves them to an SQLite database.

---

## Features

- Chat with a large language model (LLM) using Groq API.
- Automatic evaluation of responses (`low`, `medium`, `good`) based on response content.
- Logs each interaction to a JSON file for auditing.
- Stores queries, responses, and evaluation scores in an SQLite database.
- Simple FastAPI endpoints for interaction.

---

## Tech Stack

- FastAPI – Web framework for building APIs.
- Groq – For LLM-powered chat completions.
- SQLite – Database to persist queries, responses, and scores.
- Python – Core programming language.
- dotenv – For managing environment variables.

---

## Installation

1. Clone the repository:
   `git clone https://github.com/yourusername/llmops-project.git`
   `cd llmops-project`

2. Create a virtual environment and activate it:
   `python -m venv .venv`
   Windows: `.venv\Scripts\activate`
   macOS/Linux: `source .venv/bin/activate`

3. Install dependencies:
   `pip install -r requirements.txt`

4. Set up environment variables:
   Create a `.env` file with your Groq API key:
   `GROQ_API_KEY=your_groq_api_key`

---

## Usage

1. Run the FastAPI server:
   `uvicorn main:app --reload`

2. Endpoints:
   GET `/` – Returns a health check message: `{"message": "LLMOps running"}`
   POST `/chat` – Send messages to the LLM

   Example Request Body:
   `[{"role": "user", "content": "Hello, how are you?"}]`

   Example Response:
   `{"response": "I'm fine, thank you!", "quality": "good"}`

---

## File Structure
```
llmops-project/
├─ app/
│  ├─ llm.py – Handles Groq API calls
│  ├─ evaluator.py – Evaluates response quality
│  ├─ logger.py – Logs interactions to logs.json
│  └─ database.py – SQLite DB setup and save function
├─ main.py – FastAPI server
├─ requirements.txt – Python dependencies
└─ .env – Environment variables
```
---

## How it Works

1. User sends a message via `/chat`.
2. `get_response` in `llm.py` calls the Groq LLM model to get a response.
3. `evaluate_response` scores the reply based on length and content.
4. `log_interaction` writes the query, response, and timestamp to `logs.json`.
5. `save_to_db` persists the query, response, and score to SQLite.

---

## Database

- SQLite database `logs.db` with table `logs(query TEXT, response TEXT, score TEXT)`
- Each chat interaction is saved with evaluation score (`low`, `medium`, `good`)

---

## Logging

- All queries and responses are appended to `logs.json` with timestamps for auditing.

---

## Evaluation

- Responses containing `"I don't know"` → `low`
- Responses shorter than 20 characters → `medium`
- Longer/more informative responses → `good`

---

## Contributing

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/new-feature`).
3. Commit your changes (`git commit -m "Add feature"`).
4. Push to the branch (`git push origin feature/new-feature`).
5. Open a Pull Request.

---

## License

This project is licensed under the MIT License.
