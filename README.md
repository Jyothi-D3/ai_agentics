# 🤖 Multi-Model AI Comparison App

A Python-based application that compares responses from multiple AI language models using a single prompt. The app helps users evaluate model performance, response quality, speed, and accuracy from one interface.

---

# ✨ Features

- 🤖 Compare multiple AI models simultaneously
- 💬 Single prompt, multiple responses
- ⚡ Fast and lightweight interface
- 📊 Side-by-side response comparison
- 🎯 Easy model evaluation
- 🔌 OpenRouter API integration
- 🛠️ Simple configuration and setup

---

# 🏗️ Architecture

```text
                User Prompt
                     │
                     ▼
             Prompt Processing
                     │
         ┌───────────┼───────────┐
         │           │           │
         ▼           ▼           ▼
      Model 1     Model 2     Model 3
         │           │           │
         └───────────┼───────────┘
                     ▼
          Response Comparison
                     │
                     ▼
            Display Results
```

---

# 📁 Project Structure

```text
ai_agentics/
│
├── app.py
├── main.py
├── requirements.txt
├── spec.md
├── README.md
└── .gitignore
```

---

# 🛠️ Tech Stack

- Python
- Streamlit
- OpenRouter API
- OpenAI Compatible Models

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Jyothi-D3/ai_agentics.git

cd ai_agentics
```

---

## Create Virtual Environment

```bash
python -m venv .venv

source .venv/bin/activate      # macOS/Linux

# or

.venv\Scripts\activate         # Windows
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create a `.env` file.

```env
OPENROUTER_API_KEY=your_api_key
```

---

## Run the Application

```bash
python main.py
```

or

```bash
streamlit run app.py
```

---

# 🔄 Workflow

1. Enter a prompt.
2. Send the prompt to multiple AI models.
3. Collect responses.
4. Compare outputs side by side.
5. Analyze quality, relevance, and response differences.

---

# 🎯 Supported Capabilities

- AI Response Comparison
- Prompt Testing
- Model Evaluation
- Performance Analysis
- Prompt Engineering Experiments

---

# 📷 Screenshots

Create a folder named:

```text
screenshots/
├── home.png
├── comparison.png
└── results.png
```

Then include them:

```markdown
## Home

![Home](screenshots/home.png)

## Model Comparison

![Comparison](screenshots/comparison.png)
```

---

# 🚀 Future Improvements

- Add more AI models
- Export comparison results
- Save prompt history
- Response scoring
- Token usage tracking
- Performance analytics
- Dark/Light mode
- Model cost comparison

---

# 👩‍💻 Author

**Jyothi Islavath**

GitHub: https://github.com/Jyothi-D3

---

# 📄 License

This project is developed for educational and portfolio purposes.
