# Gemini-Powered AI Agent

A conversational AI assistant built using **Python, Google Gemini, LangChain and LangGraph**. This project demonstrates how to integrate an LLM with an agent workflow and stream responses in real time through a command-line interface.

## Tech Stack

- **Python** – Core programming language
- **Google Gemini API** – Language model integration
- **LangChain** – LLM integration and message handling
- **LangGraph** – AI agent creation and workflow execution
- **UV** – Python dependency and project management
- **Python-dotenv** – Environment variable management

## Features

- Integration with Google's Gemini language model.
- AI agent powered by LangGraph.
- Real-time streaming of AI-generated responses.
- Interactive command-line interface.
- Secure API key management using environment variables.

## Project Structure

```text
AI Agent/
├── main.py
├── pyproject.toml
├── uv.lock
├── .env
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sachin-raghuwanshi99/Gemini-LangGraph-AI-Agent
cd Gemini-LangGraph-AI-Agent
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 4. Run the application

```bash
uv run main.py
```

### 5. Interact with the AI assistant

Enter your questions in the terminal and receive streamed responses.

Type `quit` to exit the application.

## Future Enhancements

- Custom tools and function calling.
- Conversation memory and persistent state.
- Improved error handling and retry mechanisms.
- FastAPI integration.
- Docker-based deployment.

## Author

**Sachin Raghuwanshi**

[GitHub Profile](https://github.com/sachin-raghuwanshi99)