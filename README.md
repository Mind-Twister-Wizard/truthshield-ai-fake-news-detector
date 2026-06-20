<p align="center">
  <img src="assets/truthshield_banner.png" alt="TruthShield AI Banner" width="100%">
</p>

<h1 align="center">🛡️ TruthShield AI — Fake News Detector</h1>

<p align="center">
  <b>A public web app for fake-news detection with machine learning and real-time news verification.</b>
</p>

<p align="center">
  <a href="https://huggingface.co/spaces/alokraj2027/truthshield-ai-fake-news-detector"><img src="https://img.shields.io/badge/Live%20Demo-Hugging%20Face-yellow?style=for-the-badge&logo=huggingface" alt="Live Demo"></a>
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Web%20App-black?style=for-the-badge&logo=flask" alt="Flask">
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

---

## 🚀 Live Demo

Try the deployed app here:

👉 **https://huggingface.co/spaces/alokraj2027/truthshield-ai-fake-news-detector**

---

## 📌 Project Overview

**TruthShield AI** is a lightweight fake-news detection system designed for public use. A user can paste a news headline and article text, and the app returns a verdict such as **REAL**, **FAKE**, or **UNCERTAIN** with a confidence score.

The system combines:

- **Machine learning text classification** for fake-news pattern detection.
- **RapidAPI Real-Time News Data** for live web/news corroboration.
- **Flask web interface** for browser-based use.
- **Docker deployment** for Hugging Face Spaces.

> Important: This app is a decision-support tool, not a replacement for professional fact-checking.

---

## ✨ Key Features

- 🎨 Decorative and responsive web GUI.
- 🤖 Lightweight ML model suitable for free deployment.
- 🌐 Live news verification using RapidAPI.
- 🔐 API key is handled server-side through environment secrets.
- 📊 Model performance section displayed on the homepage.
- 🐳 Docker-ready for Hugging Face Spaces deployment.
- 🧪 Health endpoint for debugging deployment status.

---

## 🖼️ App Preview

<p align="center">
  <img src="assets/app_preview.png" alt="TruthShield AI App Preview" width="90%">
</p>

---

## 🧠 System Architecture

<p align="center">
  <img src="assets/architecture_workflow.png" alt="TruthShield AI Architecture Workflow" width="95%">
</p>

---

## 📈 Model Performance

The current lightweight deployed model reports the following test performance:

| Metric | Value |
|---|---:|
| Accuracy | **97.67%** |
| Precision | **98.81%** |
| Recall | **96.50%** |
| F1 Score | **97.64%** |
| ROC-AUC | **N/A** |

Model type:

```text
TF-IDF + Logistic Regression
```

The model is intentionally lightweight so that it can run on free hosting platforms without large PyTorch/Transformer memory requirements.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Flask |
| ML Model | Scikit-learn, Joblib |
| Live Verification | RapidAPI Real-Time News Data |
| Deployment | Hugging Face Spaces, Docker |
| Production Server | Gunicorn |

---

## 📁 Project Structure

```text
truthshield-ai-fake-news-detector/
│
├── app.py                         # Flask application
├── Dockerfile                     # Hugging Face Spaces Docker deployment
├── requirements.txt               # Python dependencies
├── README.md                      # GitHub documentation
├── .gitignore                     # Git ignore rules
├── .hfignore                      # Hugging Face ignore rules
│
├── models/
│   ├── fake_news_model.pkl        # Trained lightweight ML model
│   └── metrics.json               # Saved performance metrics
│
├── src/
│   ├── predictor.py               # Model loading and prediction logic
│   └── web_verifier.py            # RapidAPI live news verification
│
├── static/
│   ├── style.css                  # Web UI styling
│   └── script.js                  # Frontend prediction requests
│
├── templates/
│   └── index.html                 # Main web page
│
├── assets/
│   ├── truthshield_banner.png
│   ├── app_preview.png
│   └── architecture_workflow.png
│
└── docs/
    ├── HUGGINGFACE_DEPLOYMENT.md
    ├── API_SETUP.md
    └── GITHUB_UPLOAD_GUIDE.md
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Mind-Twister-Wizard/truthshield-ai-fake-news-detector.git
cd truthshield-ai-fake-news-detector
```

### 2. Create a virtual environment

For Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For Linux/Mac:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Add RapidAPI key locally

Create a file named `.env` in the project root:

```text
RAPIDAPI_KEY=your_rapidapi_key_here
RAPIDAPI_HOST=real-time-news-data.p.rapidapi.com
```

### 4. Run the app

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 🧪 Health Check

After running the app, open:

```text
/health
```

Example response:

```json
{
  "status": "ok",
  "model_loaded": true,
  "rapidapi_configured": true,
  "model_error": null,
  "version": "free-render-lightweight"
}
```

---

## 🔐 RapidAPI Configuration

Do **not** write your API key inside the code.

For Hugging Face Spaces:

```text
Settings → Variables and secrets → New secret
```

Add:

```text
RAPIDAPI_KEY = your_rapidapi_key_here
```

Then add public variable:

```text
RAPIDAPI_HOST = real-time-news-data.p.rapidapi.com
```

---

## 🤗 Deploy on Hugging Face Spaces

This project is ready for Hugging Face Spaces with **Docker**.

Use these settings:

| Setting | Value |
|---|---|
| Space SDK | Docker |
| Docker Template | Blank |
| Hardware | CPU Basic / Free |
| Visibility | Public |

Detailed instructions are available in:

```text
docs/HUGGINGFACE_DEPLOYMENT.md
```

---

## ⚠️ Limitations

- The system may be wrong on satire, opinion pieces, very short text, or newly emerging claims.
- Live web verification depends on RapidAPI availability, plan, endpoint access, and quota.
- A low live-web score does not always prove fake news; it may also mean the API did not find matching coverage.
- The lightweight model is optimized for public deployment, not for maximum deep-learning accuracy.

---

## 🔮 Future Improvements

- Add a stronger transformer-based model for paid GPU/CPU deployment.
- Add explainability using highlighted suspicious words.
- Add source credibility scoring.
- Add multilingual support for Hindi and Bengali news.
- Add feedback collection from users.
- Add confidence calibration and ROC-AUC calculation.

---

## 👨‍💻 Author

**Alok Raj**  
M.Tech CSE Student | AI/ML Researcher | Deep Learning Enthusiast

- GitHub: [Mind-Twister-Wizard](https://github.com/Mind-Twister-Wizard)
- Hugging Face: [alokraj2027](https://huggingface.co/alokraj2027)

---

## 📄 License

This project is released under the MIT License.
