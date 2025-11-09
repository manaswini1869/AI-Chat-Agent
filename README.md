# AI Chat Agent 🤖

[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-blueviolet)](https://openai.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

An **interactive AI chat agent** built with **LangChain**, **LangGraph**, and **OpenAI**, capable of performing tasks via tools and maintaining dynamic conversation flow. Perfect for experimentation, automation, or integration into apps.

---

## Features
- **Interactive CLI**: Chat with the AI in real-time.
- **Multi-Tool Support**: Includes a calculator and personalized greeting tool.
- **Context-Aware Responses**: Powered by `ChatOpenAI` for intelligent answers.
- **Streamed Output**: Responses appear as they are generated.
- **Easy to Extend**: Add your own tools or APIs effortlessly.

## Quick Start

### Prerequisites
- Python 3.10+
- OpenAI API key (stored in `.env`)

### Installation
```bash
git clone https://github.com/manaswini1869/ai-chat-agent.git
cd ai-chat-agent
uv install -r requirements.txt
```

### Environment Setup

Create a .env file in the root directory:

OPENAI_API_KEY=your_openai_api_key_here

### Running the Agent
python main.py


Type your messages in the terminal.

Type exit to quit.

Example Interaction
Welcome to the AI Chat Agent. Type 'exit' to quit.
You can ask me anything!

You: hello
AI: Hello! I hope you are having a great day!

You: add 5 and 3
AI: The result of adding 5 and 3 is 8.


## License

This project is licensed under the MIT License.

