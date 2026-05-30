## Project Flow

1. Company documents are stored in `backend/data/`.

2. `data_ingestion.py` loads the documents, splits them into chunks, generates embeddings, and stores them in Pinecone.

3. The user enters a question through the React frontend: `chat-input.jsx`.

4. `chat-bot.jsx` sends the question to the FastAPI backend through the `/chat` endpoint in `main.py`.

5. `main.py` receives the request and calls `generate_answer()` from `generation.py`.

6. `generation.py` calls `retrieve_documents()` from `retrieval.py`.

7. `retrieval.py` searches Pinecone and returns the most relevant document chunks.

8. `generation.py` combines the retrieved context with the user's question and sends it to gpt-4.1-mini.

9. gpt-4.1-mini generates an answer based on the retrieved company documents.

10. The generated answer is returned to `main.py`.

11. `main.py` sends the answer back to the React frontend.

12. `chat-bot.jsx` updates the chat history and displays the answer using `chat-message.jsx`.
