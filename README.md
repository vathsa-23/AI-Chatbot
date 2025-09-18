    # 🤖 AI Chatbot

A Python-based **AI Chatbot** that automates chat interaction and provides **friendly, witty AI responses** using OpenAI GPT.  

---

## ✨ Features
- 🤖 **AI Conversations** → Friendly, motivating, slightly sassy responses in English, Hindi, Telugu.
- 🖥️ **Automation** → Sends and receives messages automatically via Chrome using PyAutoGUI.
- 📋 **Message Cleaning** → Removes timestamps and extra spaces.
- 🔄 **Continuous Listening** → Tracks new messages and responds in real-time.
- ⚙️ **Configurable for Any Chat App** → Can work with WhatsApp, Messenger, or others if coordinates are set properly.

---

## 🛠️ Tech Stack
- **Python 3.11+**
- `openai` → OpenAI GPT-3.5-turbo
- `pyautogui` → Automation
- `pyperclip` → Clipboard handling
- **APIs** → OpenAI API only

---

## ⚙️ Installation

1. Clone the repository:
```bash
      git clone https://github.com/vathsa-23/AI-Chatbot.git
      cd AI-Chatbot

2. Install dependencies:- 
    pip install -r requirements.txt


3. 🔑 API Keys Setup
    You need one API key:
    OPENAI_API_KEY → from OpenAI
    ** Security Note
    This project reads keys from your system environment variables.**
    
    On Windows (PowerShell):
    setx OPENAI_API_KEY "your_key_here"

    ⚠️ Restart your terminal after setting.
    ⚠️ Hardcoding keys in code is risky and not recommended.

▶️ Usage
    Run the chatbot:
    
    python src/bot.py
    
    Speak or send messages in your chat app.
    Examples:
    
    "Hi!"
    "Tell me a joke."
    "Explain quantum physics simply."
    Note: For other chat apps, set coordinates in bot.py (CHROME_CLICK, CHAT_TOP_LEFT, CHAT_BOTTOM_RIGHT, INPUT_BOX, SCROLL_BAR) according to the app window


    🗂️ **Project Structure & Code Explanation**


    getcursor.py
    
    Helper script to get cursor coordinates on your screen.
    Run it to find positions needed to configure bot.py.

    aiclient.py

    Handles OpenAI GPT communication.  
    Reads OPENAI_API_KEY from environment variables.
    ask_ai(chat_history) sends messages to GPT and returns a natural reply.

    bot.py
    Main automation script using PyAutoGUI.

    Coordinates:
    
    CHROME_CLICK → Clicks the chat app icon.
    CHAT_TOP_LEFT & CHAT_BOTTOM_RIGHT → Rectangle to read chat messages.
    INPUT_BOX → Where the bot pastes and sends responses.
    SCROLL_BAR → Scrolls chat to bottom.

    Workflow:
    Scrolls to bottom.
    Reads the latest message.
    Sends message to GPT via aiclient.py.
    Pastes and sends reply.
    Loops continuously.
    Customizable for any chat application by changing coordinates.

    How the AI works
    
    Uses GPT-3.5-turbo with a system prompt: Friendly, motivating, slightly sassy personality , Can reply in English, Hindi, Telugu,Explains concepts, gives advice, and interacts naturally.
