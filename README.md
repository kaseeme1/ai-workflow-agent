Last update 10/23/2026
# AI Workflow Agent 

A FastAPI backend that streams AI-generated answers from the Groq API (Llama 3.3 70B) and runs multi-step workflow pipelines.

## What it does

- **`/api/ask`**: Send a question and get an answer back in real time, streamed word by word using Server-Sent Events. The AI is prompted to cite its sources inline ([1], [2]) and list them at the end.
- **`/api/workflow/run`**: Runs a series of steps in order, passing data from one step to the next. Each step is a simple async function, so new steps (like calling another API or cleaning data) can be plugged in easily. The current steps are examples that show how the pipeline works.
- **`/health`**: Quick check that the server is running.

## Tech used

- Python 3.9+
- FastAPI + Uvicorn
- Groq API (Llama 3.3 70B)
- Pydantic / pydantic-settings for config
- python-dotenv for keeping the API key out of the code

## How to run it

1. Clone the repo and go into the backend folder:
   ```bash
   git clone https://github.com/kaseeme1/ai-workflow-agent.git
   cd ai-workflow-agent/backend
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the `backend` folder with your Groq key:
   ```
   GROQ_API_KEY=your_key_here
   ```
4. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Open http://localhost:8000/docs to try the endpoints in the browser.

## Example

```bash
curl -N -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is DevOps?"}'
```

The answer streams back in chunks and ends with `[DONE]`.

## What I learned

- Building a REST API with FastAPI and organizing it into routes, services, and config
- Streaming responses with Server-Sent Events
- Keeping secrets out of code with environment variables
- Designing a pipeline where each step passes its results to the next

## Next steps

- Replace the example workflow steps with real integrations
- Add a frontend to display streamed answers
