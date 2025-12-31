# Chatbot Project

## Overview
This is a Python-based chatbot that can:
- Greet the user
- Store and retrieve the user's name
- Recognize simple intents like greetings, exit commands, asking for name, and providing name
- Handle conversation flow with a memory module

The project is modular with:
- `Conversation` module: handles user input and conversation flow
- `Memory` module: stores and retrieves user information
- `Pipeline` module: processes and tokenizes input, determines intent

## Folder Structure
Chatbot/
│
├── Src/
│ └── chatbot/
│ ├── conversation.py
│ ├── memory.py
│ └── nlp_pipeline.py
│
├── main.py
├── .gitignore
└── README.md



## Installation
1. Clone the repository:
```bash
git clone https://github.com/Bipin-018/Chatbot.git

2. Create a virtual environment and activate it:

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
Install dependencies (if any). Currently, only standard Python libraries are used.

How to Run

python main.py

-The bot will prompt you for input.

-Type exit or bye to end the conversation.

-Type greetings like hi to start conversation.

Features

-Greeting Detection: Recognizes words like "hi", "hello", "hey".

-Exit Detection: Recognizes "exit" or "bye".

-Name Storage: Stores the user's name and can recall it.

-Intent Recognition: Differentiates between greeting, exit, asking for name, and providing name.

Future Work
-Expand NLP capabilities with better intent classification.

-Add more conversational context handling.

-Integrate with AI or machine learning models for smarter responses.

Author
Bipin


