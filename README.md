<img width="1886" height="834" alt="Dchatbot" src="https://github.com/user-attachments/assets/ed03ea8a-0ea3-441b-910e-8f2d097f6f78" />


## 🤖 Programming Tutor Chatbot

A beginner-friendly desktop chatbot application developed using **Python and Tkinter** to help users understand basic programming concepts through an interactive conversational interface.

The chatbot uses **fuzzy string matching** and **intent-based response handling** to identify user questions and provide relevant programming explanations.

## ✨ Features

- 💬 **Interactive Chat Interface** – Ask programming-related questions through a simple conversational UI.
- 🧠 **Programming Assistance** – Get answers to basic programming questions and concepts.
- 🔍 **Fuzzy Matching** – Recognize user inputs even when they differ slightly from predefined questions.
- 🎯 **Intent-Based Responses** – Identify user intents and retrieve suitable responses from JSON data.
- 🖼️ **User & Bot Avatars** – Display separate avatars for a more engaging chat experience.
- 📜 **Scrollable Chat Window** – Navigate through previous messages.
- ⌨️ **Quick Message Sending** – Send messages using the Enter key or Send button.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Tkinter | Desktop graphical user interface |
| FuzzyWuzzy | Approximate string matching |
| JSON | Intent and response data storage |
| Pillow (PIL) | Image loading and handling |

## 📁 Project Structure

```text
Programming-Tutor-Chatbot/
├── assets/                 # User and chatbot avatar images
├── data/
│   └── intents.json        # Predefined intents and responses
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
└── README.md
```

*Update this structure to reflect the actual filenames and folders in your repository.*

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Programming-Tutor-Chatbot.git
cd Programming-Tutor-Chatbot
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the required packages manually:

```bash
pip install fuzzywuzzy pillow
```

Tkinter is included with many standard Python installations. On some Linux distributions, it may need to be installed separately.

### 4. Run the Application

```bash
python main.py
```

## 🧩 How It Works

1. The user enters a programming-related question.
2. The chatbot processes the input and compares it with predefined questions using fuzzy matching.
3. The system identifies the closest matching intent.
4. A relevant response is retrieved from the JSON data.
5. The chatbot displays the response in the conversation window.

## 🚀 Future Enhancements

- 📚 Expand the programming knowledge base.
- 💻 Add support for multiple programming languages.
- 🧠 Improve intent recognition and response matching.
- 📝 Introduce interactive programming examples and quizzes.
- 💾 Save and restore previous conversations.
- 🎨 Add customizable chat themes.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

## 📄 License

No license has been specified yet. Add a `LICENSE` file if you intend to distribute the project under specific open-source terms.

---

⭐ If you find this project useful, consider giving the repository a star!
