# Conversational Chatbot with Memory

A Python-based chatbot that remembers user information and maintains conversational context.

## Features

- 🧠 **Memory System**: Remembers name, age, and location
- 💬 **Context Awareness**: "Tell me more" references previous topics
- 📝 **Conversation History**: Recalls what you said
- 💾 **File Persistence**: Memory survives across sessions
- ❓ **Help Command**: Lists all available features
- 🗣️ **Small Talk**: Responds to greetings, thanks, and feelings
- 📊 **Profile Summary**: "What do you know about me?" shows all stored info

## Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/chatbot.git

# Navigate to directory
cd chatbot

# Run the chatbot
python main.py
```

## Example Conversation
```
Bot: Hello there.
You: hi
Bot: Hello! What's your name?
You: Alice
Bot: Hello there Alice!

You: I am 25
Bot: Got it! You're 25 years old.

You: tell me more
Bot: That's a good age! What do you like to do in your free time?

You: I live in Patan
Bot: Nice! You're from Patan.

You: what do you know about me?
Bot: Your name is Alice. you're 25 years old. you're from Patan.

You: help
Bot: [Lists all available commands]

You: bye
Bot: Goodbye! Nice talking to you.
```

## Technical Architecture

### Modular Design
- **Memory Module**: Handles data storage (profile, preferences, context, history)
- **NLP Pipeline**: Intent detection and text processing
- **Conversation Module**: Dialog management and state handling

### Intent Detection
Rule-based pattern matching with priority system:
- Exit (100) → Greet (97) → Store/Ask intents (90-99) → Small talk (84-87) → Unknown (0)

### Data Persistence
Saves user profile to `chatbot_memory.json` on exit, loads on startup.

## Project Structure
```
chatbot/
├── main.py                 # Entry point
├── README.md              # This file
├── Src/
│   └── chatbot/
│       ├── conversation.py    # Dialog management
│       ├── memory.py          # Data storage
│       └── nlp_pipeline.py    # Intent detection
└── chatbot_memory.json    # Saved memory (auto-generated)
```

## Available Commands

- `hello`, `hi` - Greet the bot
- `my name is [name]` - Tell your name
- `I am [age]` - Tell your age
- `I live in [location]` - Tell your location
- `what is my name/age/location?` - Recall stored info
- `what do you know about me?` - Show full profile
- `tell me more` - Get follow-up on last topic
- `what did I say?` - Recall your last message
- `how are you?` - Small talk
- `thank you` - Express gratitude
- `help` - List all commands
- `bye`, `exit` - End conversation

## What I Learned

- Object-oriented programming in Python
- State management and conversation flow
- Data structures (dictionaries, lists)
- File I/O and JSON serialization
- Modular code architecture
- Algorithm design for pattern matching

## Future Improvements

- Machine learning-based intent classification (scikit-learn)
- Sentiment analysis
- Named entity recognition
- Multi-user support
- GUI interface
- Voice input/output

## Technologies Used

- Python 3
- JSON for data persistence

## Author

Bipin Dhungel

## License

MIT License

---

**Status**: ✅ Complete (v1.0) - January 2026