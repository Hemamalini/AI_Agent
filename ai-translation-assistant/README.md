# Intelligent AI Translation Agent

Intelligent AI Translation Agent is a command-line translation assistant built with Python and
[smolagents](https://github.com/huggingface/smolagents). It uses a
locally hosted Gemma model through Ollama to interpret translation
requests and invoke a custom translation tool powered by the
LibreTranslate API.

The project demonstrates how an LLM-based agent can go beyond generating
text by deciding when to call an external tool and using the tool's
response to produce a final result.

## Features

-   **Agent-based workflow:** Uses `smolagents.CodeAgent` to orchestrate
    the translation task.
-   **Local language model:** Connects to Gemma running locally through
    Ollama.
-   **Custom tool integration:** Exposes a Python translation function
    with the `@tool` decorator.
-   **Automatic source-language detection:** Requests LibreTranslate to
    detect the source language.
-   **Simple command-line interface:** Prompts for text and a target
    language code, then displays the translated result.

## Technology Stack

  Technology             Purpose
  ---------------------- -----------------------------------------------
  Python                 Application development
  smolagents             Agent orchestration and custom tool execution
  Ollama                 Local LLM runtime
  Gemma (`gemma4:e2b`)   Language model
  LiteLLM                Integration with the Ollama-hosted model
  LibreTranslate         Translation API
  Requests               HTTP communication with the translation API

## How It Works

1.  Intelligent AI Translation Agent asks the user for the text to translate and the target
    language code.
2.  The agent receives the translation request and determines that the
    translation tool is required.
3.  The custom `translate_text` tool sends the text to LibreTranslate.
4.  LibreTranslate returns the translated text.
5.  The agent returns the result, which the command-line interface
    displays.

``` text
User input
    |
    v
Intelligent AI Translation Agent (smolagents CodeAgent)
    |
    v
Gemma model via Ollama
    |
    v
translate_text tool
    |
    v
LibreTranslate API
    |
    v
Translated text
    |
    v
Command-line output
```

## Prerequisites

Before running the project, make sure you have:

-   Python installed.
-   [Ollama](https://ollama.com/) installed and running.
-   The Gemma model used by the project available in Ollama.
-   Internet access to reach the configured LibreTranslate API endpoint.

## Installation

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

``` powershell
python -m venv agent_env
.\agent_env\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
python3 -m venv agent_env
source agent_env/bin/activate
```

### 3. Install Python dependencies

``` bash
pip install smolagents litellm requests
```

### 4. Start Ollama and download the model

Make sure the Ollama service is running, then pull the model:

``` bash
ollama pull gemma4:e2b
```

The application is configured to connect to Ollama at:

``` text
http://127.0.0.1:11434
```

If your Ollama service uses a different address, update the `api_base`
value in `agentTranslator.py`.

## Usage

Run the translation agent:

``` bash
python agentTranslator.py
```

Enter the text and target language code when prompted.

### Example

``` text
Enter text to translate: Happy new year 2027, Hemamalini
Enter target language code (e.g., fr, en, de): fr

=============================================
         AI TRANSLATION ASSISTANT
=============================================

INPUT:
Happy new year 2027, Hemamalini

TRANSLATE TO:
fr

FINAL:
Bonne nouvelle année 2027, Hemamalini

=============================================
```

The example translates the input into French (`fr`).

## Project Structure

``` text
.
├── agentTranslator.py   # Agent configuration, translation tool, and CLI
└── README.md            # Project documentation
```

## Configuration Notes

-   **Model:** The current configuration uses `ollama_chat/gemma4:e2b`.
-   **Ollama endpoint:** The default local endpoint is
    `http://127.0.0.1:11434`.
-   **Translation service:** The translation tool currently sends
    requests to `https://libretranslate.com/translate`.
-   **Target language:** Enter a language code supported by the
    configured LibreTranslate service, such as `fr`, `en`, or `de`.

The translation API is an external service, so its availability and
supported languages depend on that service. The project currently uses
the public LibreTranslate endpoint configured in the source code.

## What I Learned

Building Intelligent AI Translation Agent provided hands-on experience with:

-   Creating custom agent tools using Python's `@tool` decorator.
-   Understanding how an agent decides when to invoke a tool.
-   Connecting a locally hosted LLM to an agent workflow with Ollama and
    LiteLLM.
-   Integrating an external API into an AI application.
-   Processing tool responses and presenting a clean final result.

## Future Improvements

Potential next steps for the project include:

-   Add support for configurable translation API endpoints.
-   Improve input validation and user-friendly error handling.
-   Add a language selection list or language-code lookup.
-   Add automated tests for the translation tool.
-   Provide a graphical or web-based user interface.

## Acknowledgements

-   [Hugging Face smolagents](https://github.com/huggingface/smolagents)
-   [Ollama](https://ollama.com/)
-   [LiteLLM](https://github.com/BerriAI/litellm)
-   [LibreTranslate](https://libretranslate.com/)

------------------------------------------------------------------------

**Intelligent AI Translation Agent --- a hands-on project exploring practical AI agents, tool
calling, and local LLM integration.**
