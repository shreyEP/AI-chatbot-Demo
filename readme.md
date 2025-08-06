# Conversational AI Service Manager

This project features a sophisticated, conversational AI agent built with **LangChain** and a locally-hosted LLM served by **Ollama**. The agent is integrated into a **Django** backend, providing a powerful natural language interface to manage and recommend services stored in a database.

## Architectural Overview

The system processes user requests through a Django API endpoint. The request is passed to a LangChain agent, which uses a ReAct framework to reason about the user's intent. The agent leverages a set of custom tools to interact with the database and uses a local LLM (e.g., Gemma3 via Ollama) to generate responses.

-----

## Features

  - **Natural Language Commands**: Create, record, and find services using plain English.
  - **Dynamic Tool Usage**: The agent intelligently selects the correct tool (`create`, `record`, `recommend`) based on the user's query.
  - **Local & Private**: All language processing is handled locally by Ollama, ensuring data privacy and eliminating external API dependencies.
  - **Extensible**: Easily add new tools or enhance existing ones to expand the agent's capabilities.
  - **Asynchronous API**: Built with Django for a robust and scalable web interface.

-----

## Core Technologies

  - **Backend**: Django
  - **AI Framework**: LangChain
  - **LLM Serving**: Ollama
  - **Database**: PostgreSQL (can be swapped for other Django-supported databases)
  - **Language**: Python

-----

## Getting Started

Follow these instructions to set up and run the project locally.

### Prerequisites

  - Python 3.9+
  - Ollama installed and running
  - PostgreSQL or another database server

### 1\. Set Up the LLM

First, pull the model that the agent will use via the Ollama CLI.

```bash
ollama pull gemma3
```

### 2\. Clone and Prepare the Project

Clone the repository to your local machine.

```bash
git clone https://github.com/your-username/your-project.git
cd your-project
```

Create and activate a Python virtual environment.

```bash
# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
venv\Scripts\activate
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

### 3\. Configure the Database

Update the `DATABASES` setting in `your_project/settings.py` with your database credentials. After configuration, apply the migrations.

```bash
python manage.py migrate
```

### 4\. Run the Server

Start the Django development server.

```bash
python manage.py runserver
```

The API is now live and accessible at `http://127.0.0.1:8000/api/chat/`.

-----

## API Usage

Interact with the agent by sending `POST` requests to the chat endpoint.

**Endpoint**: `/api/chat/`
**Method**: `POST`
**Body**:

```json
{
	"message": "Your natural language instruction here..."
}
```

### Example Requests

#### Create a Service

```json
{
	"message": "Add a new service: The Corner Bookstore|A quiet place with a great selection of classic literature."
}
```

#### Get a Recommendation

```json
{
	"message": "I'm looking for a good place to get coffee."
}
```

#### Record an Interaction

```json
{
	"message": "Record that user 101 just used service 55."
}
```

-----

## Agent Capabilities (Tools)

The agent's functionality is defined by the following custom tools:

  - `create_service_tool`: Adds a new service to the database. Expects a name and description separated by a `|`.
  - `record_service_interaction_tool`: Logs a user's interaction with a service. Expects a `user_id`, `service_id`, and `action` separated by `|`.
  - `recommend_services_tool`: Performs a keyword-based search to find relevant services based on a user's query.

-----

## Future Enhancements

  - **Semantic Search**: Upgrade the recommendation tool from keyword matching to vector-based semantic search using `pgvector` for more accurate results.
  - **Conversation Memory**: Integrate memory into the agent to enable multi-turn, stateful conversations where the agent remembers previous interactions.
  - **LangGraph Implementation**: For more complex, multi-step processes, the agent could be re-architected using LangGraph to create a more robust and controllable workflow.