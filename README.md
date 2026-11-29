# AI Browser Automation Agent 🤖🌐

An intelligent Python-based browser assistant that allows users to interact with the web using voice commands. It understands natural language commands, searches the internet, opens relevant webpages, extracts useful information, and generates simple summaries using a locally running AI model.

## 🚀 Features

- **Voice Commands:** Accepts user commands through a microphone.
- **Natural Language Understanding:** Uses Qwen 2.5 (3B) through Ollama to understand English, Hindi, and Hinglish commands.
- **Web Search:** Uses the Tavily API to search for relevant information online.
- **Browser Automation:** Uses Playwright to automatically open and navigate webpages.
- **Content Extraction:** Extracts useful article content while ignoring unnecessary webpage elements.
- **AI Summarization:** Generates easy-to-understand summaries of extracted content.
- **Voice Response:** Uses text-to-speech to read summaries aloud.
- **Command Handling:** Supports commands such as searching for information and opening Google.

## 🛠️ Technologies Used

- Python
- Ollama
- Qwen 2.5 (3B)
- Playwright
- Tavily API
- SpeechRecognition
- PyAudio
- pyttsx3
- Python-dotenv

## ⚙️ How It Works

1. The user gives a voice command.
2. Qwen AI understands the command and identifies the required action.
3. Tavily searches the internet for relevant results.
4. Playwright opens the selected webpage automatically.
5. The content extractor collects the main webpage content.
6. Qwen generates a simple summary.
7. The assistant reads the summary aloud.

## 🎯 Project Goal

The goal of this project is to make web browsing easier and more interactive by combining AI, voice recognition, web search, and browser automation in one Python application.

## 🔮 Future Improvements

- Build a graphical user interface (GUI).
- Add a text-based command option.
- Implement a Stop button to cancel ongoing tasks.
- Improve browser interaction and automation.
- Add support for more natural voice commands.
