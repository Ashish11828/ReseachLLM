# ReseachLLM — AI Research Assistant

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?logo=render&logoColor=white)](https://reseachllm.onrender.com)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Powered%20by-Groq-F55036)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A lightweight, fast AI Research Assistant web application built with **Streamlit** and the **Groq API**. Ask research questions, explore concepts, and carry out multi-turn conversations powered by Meta's Llama 3 models running on Groq's low-latency inference engine.

**Live App:** [https://reseachllm.onrender.com](https://reseachllm.onrender.com)

---

## Features

- **Interactive Chat Interface**: Clean Streamlit chat UI with persistent multi-turn conversation history (`st.session_state`).
- **Fast LLM Inference**: Uses Groq's API with `llama-3.3-70b-versatile` (default) and `llama-3.1-8b-instant`.
- **Flexible & Secure API Key Setup**: Enter your Groq API key directly in the sidebar, load it automatically from a local `.env` file / environment variable, or configure Streamlit Secrets for cloud deployment.
- **Customizable Generation Controls**: Switch models, adjust response temperature (`0.0` – `1.0`), and clear conversation history from the sidebar.
- **Graceful Error Handling**: Clear feedback on invalid keys or API issues without corrupting the conversation state.

---

## Tech Stack

- **Frontend / App Framework**: [Streamlit](https://streamlit.io/)
- **LLM Inference**: [Groq Python SDK](https://github.com/groq/groq-python)
- **Environment Management**: [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## Project Structure

```text
ReseachLLM/
├── .streamlit/
│   └── config.toml      # Streamlit UI theme & browser settings
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules (protects .env & secrets.toml)
├── LICENSE              # MIT License
├── README.md            # Project documentation
├── requirements.txt     # Python dependencies
└── resarchllm.py        # Main Streamlit application
```

---

## Getting Started

### Prerequisites

- Python **3.9** or higher
- A Groq API key (create one at [console.groq.com/keys](https://console.groq.com/keys))

### 1. Clone the Repository

```bash
git clone https://github.com/Ashish11828/ReseachLLM.git
cd ReseachLLM
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your Groq API Key (Optional)

You can provide your API key in any of three ways (checked in this priority order):

1. **Sidebar Input** — Paste your key directly into the password field in the app sidebar when running.
2. **Environment Variable / `.env` File** — Copy `.env.example` to `.env` and set your key:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env`:
   ```env
   GROQ_API_KEY=gsk_your_actual_key_here
   ```
3. **Streamlit Secrets** — Create `.streamlit/secrets.toml` (git-ignored) with:
   ```toml
   GROQ_API_KEY = "gsk_your_actual_key_here"
   ```

### 5. Run the Application

```bash
streamlit run resarchllm.py
```

Streamlit will start a local server and open the app in your browser (typically at `http://localhost:8501`).

---

## Deploying to Streamlit Community Cloud

1. Push this repository to GitHub.
2. Sign in to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select the `Ashish11828/ReseachLLM` repository, branch `main`, and main file path `resarchllm.py`.
4. Under **Advanced settings → Secrets**, add:
   ```toml
   GROQ_API_KEY = "gsk_your_actual_key_here"
   ```
5. Click **Deploy**.

---

## Contributing

Contributions, bug reports, and feature suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
