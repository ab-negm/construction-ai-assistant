# 🏗️ ConstructAI Assistant

An AI-powered web application built to streamline construction project management workflows — from contract analysis to real-time safety checklists.

Built with Python, Streamlit, and the Anthropic Claude API.

---

## Features

| Feature | Description |
|---|---|
| 📄 **Document Analyzer** | Paste any construction contract or scope of work and get a structured breakdown of parties, deadlines, financial terms, and risks |
| ⚠️ **Risk Assessor** | Input project details and receive a full risk register with likelihood/impact scoring and mitigation strategies |
| 🦺 **Safety Checklist Generator** | Generate tailored, downloadable site safety checklists based on your specific work activities and site conditions |
| 💬 **Project Chat** | Ask any construction-related question — contracts, regulations, materials, scheduling — and get expert-level answers |

---

## Tech Stack

- **Python 3.11+**
- **Streamlit** — web UI framework
- **Anthropic Claude API** — AI reasoning engine
- **python-dotenv** — environment variable management

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/construction-ai-assistant.git
cd construction-ai-assistant
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API key
```bash
cp .env.example .env
```
Open `.env` and replace `your_api_key_here` with your [Anthropic API key](https://console.anthropic.com/).

### 5. Run the app
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`.

---

## Project Structure

```
construction-ai-assistant/
├── app.py                  # Main Streamlit application
├── requirements.txt
├── .env.example            # API key template (do not commit .env)
├── .gitignore
└── utils/
    ├── __init__.py
    ├── client.py           # Anthropic API client wrapper
    ├── analyzer.py         # Document analysis logic
    ├── risk.py             # Risk assessment logic
    ├── safety.py           # Safety checklist generation
    └── chat.py             # Multi-turn chat logic
```

---

## Use Cases

- **Project Managers** reviewing contracts before signing
- **Site Managers** generating daily safety briefings
- **Estimators** understanding risk exposure on a new tender
- **Junior Engineers** getting instant answers on regulations and best practices

---

## Roadmap

- [ ] PDF upload support for document analysis
- [ ] Export risk register as Excel (.xlsx)
- [ ] Multi-language support (Arabic, French)
- [ ] Integration with project management tools (Procore, Aconex)
- [ ] BIM metadata analysis

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## License

[MIT](LICENSE)

---

## Author

Built as a demonstration of AI integration in the construction industry.
