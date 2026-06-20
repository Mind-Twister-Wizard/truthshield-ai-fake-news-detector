# Deploy TruthShield AI on Hugging Face Spaces

Follow these beginner-friendly steps to deploy the app.

## 1. Create a Space

Go to Hugging Face and click **New Space**.

Use:

```text
Space name: truthshield-ai-fake-news-detector
License: MIT
SDK: Docker
Docker template: Blank
Hardware: CPU Basic / Free
Visibility: Public
```

## 2. Upload files

Upload all files from this project folder. The most important files are:

```text
Dockerfile
app.py
requirements.txt
models/
src/
static/
templates/
```

## 3. Add secrets

Open:

```text
Settings → Variables and secrets
```

Add private secret:

```text
RAPIDAPI_KEY = your_rapidapi_key_here
```

Add public variable:

```text
RAPIDAPI_HOST = real-time-news-data.p.rapidapi.com
```

## 4. Wait for build

Open the logs. You should see Gunicorn running on port 7860:

```text
Listening at: http://0.0.0.0:7860
```

## 5. Open the App tab

After the Space status becomes **Running**, click **App**.
