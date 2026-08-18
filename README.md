---
title: deep_research
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---

# Deep Research

A multi-agent research app powered exclusively by Gemini. It follows the flow
implemented in `../4_lab4.ipynb`:

1. Gemini plans a configurable set of searches.
2. The free `ddgs` package retrieves public web results.
3. Gemini summarizes the searches concurrently and writes a cited report.
4. Gemini formats and sends the report by email (or Pushover when configured).

## Setup

Install the local dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in this directory or a parent directory:

```dotenv
GOOGLE_API_KEY=your_google_ai_studio_key

# Optional; these defaults match the notebook.
GEMINI_MODEL_NAME=gemini-3.5-flash-lite
HOW_MANY_SEARCHES=5
SEARCH_RESULTS_PER_QUERY=5
USE_EMAIL=true
SEND_REPORT=true

# Required when USE_EMAIL=true.
EMAIL_ADDRESS=you@example.com
EMAIL_SMTP_SERVER=smtp.example.com
EMAIL_APP_PASSWORD=your_app_password
```

`GEMINI_MODEL_NAME` is validated to ensure a non-Gemini model cannot be selected.
No OpenAI API key or paid OpenAI web-search tool is used.

Run the app from this folder:

```bash
python app.py
```

## Deploy on Render's free plan

The included `render.yaml` configures a free Python web service and disables
automatic report email delivery for the public deployment.

1. Create a repository containing the contents of this directory at its root.
   In other words, `app.py`, `requirements.txt`, and `render.yaml` should be at
   the top level of the repository.
2. In Render, choose **New > Blueprint** and connect the repository.
3. Keep **Blueprint Path** set to the default `render.yaml`.
4. Enter the requested secret values:
   - `GOOGLE_API_KEY`: your Google AI Studio API key.
   - `GRADIO_USERNAME`: a username for the deployed app.
   - `GRADIO_PASSWORD`: a strong password for the deployed app.
5. Apply the Blueprint and wait for the first deploy to complete.

Render will assign the service an HTTPS `onrender.com` URL. Keep the Gradio
login enabled so anonymous visitors cannot consume your Gemini free-tier quota.

To enable email later, set `SEND_REPORT=true`, `USE_EMAIL=true`, and add the
three `EMAIL_*` secrets shown above in the Render dashboard.
