# Devbot: Your Personal AI Programming Assistant

Devbot is a Streamlit chatbot that answers software programming questions
and explains software concepts. It's powered by Groq (model: openai/gpt-oss-20b).
Created by Gavin, an IT student at SNHU, as a project for his scripting class.

## Features

- **Chat mode**: ask Dev programming questions; a few common greetings get instant canned replies
- **File upload**: upload a file in the sidebar and Dev will analyze/debug it
- **File Creator**: describe a file and the AI generates and saves it
- **Language DB**: add, search, update, and delete programming languages (stored with `shelve`)
- **Language Info panel**: the sidebar shows details when you mention a language in chat
- **News ticker**: scrolling Hacker News headlines across the top, plus a "View Articles" button
- **Hacker-terminal theme** and a name check with access granted/denied effects

## Requirements

- Python 3.x
- A free Groq API key (https://console.groq.com)
- Windows (the File Creator's "Open folder" button uses `os.startfile`)

## Installation

1. Clone the repo:
   git clone https://github.com/gavinhelvie/Dev-AI-Bot
   cd [folder name]
2. Install dependencies:
   pip install -r requirements.txt
3. Create `.streamlit/secrets.toml` and add your key:
   GROQ_API_KEY = "your-key-here"
4. Put `config.toml` in the `.streamlit/` folder too (it holds the theme).

## Usage

pip install -r requirements.txt

add your key to .streamlit/secrets.toml

python -m streamlit run devaibot.py

Enter your name (capitalized, letters only, e.g. "Gavin"), then pick a mode in the sidebar.

## Project Structure

| File | Purpose |
|---|---|
| devaibot.py | Main app: name check, chat, mode switching |
| file_creator.py | AI-powered file generation |
| language_database.py | shelve database + Language DB UI |
| news_ticker.py | Scrapes Hacker News and shows the ticker |
| config.toml | Streamlit theme |

## Notes

- This is for education purposes only.
