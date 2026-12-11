# InternSure AI - Agentic AI Upgrade (Company Module)

This version upgrades the starter Flask project with a LangGraph workflow and an OpenAI API-powered explanation step.

## What the first module does

1. Website check: tries to reach the website and reads its page title.
2. Domain comparison: compares the recruiter email domain with the supplied company website domain.
3. LLM explanation: explains only the evidence provided to it and suggests follow-up checks.
4. Final report: combines the results into an illustrative indicator score.

**Important:** This is not a company registry lookup, employee-directory lookup, or proof of recruiter employment. A website responding or an email domain matching does not prove an offer is genuine. The score is a simple demonstration score, not a trained model or calibrated probability.

## Folder structure

```text
InternSure-AI/
  backend/
    agents/
      __init__.py
      company_agent.py
    app.py
  frontend/
    index.html
    style.css
    script.js
  .env.example
  .gitignore
  requirements.txt
  README.md
```

## Requirements

- Python 3.10 or newer
- VS Code
- Internet connection for website checks and the LLM API
- An OpenAI API key with API billing/credits enabled

## Windows installation

Open VS Code, choose **File > Open Folder**, and open the `InternSure-AI` folder.

Open the VS Code terminal (**Terminal > New Terminal**) and run:

```powershell
python --version
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configure the API key

In the project root, make a copy of `.env.example` and name the copy `.env`.

Open `.env` and replace `your_api_key_here` with your own key:

```text
OPENAI_API_KEY=your_real_api_key
OPENAI_MODEL=gpt-5.5
```

Do not share your API key, upload `.env` to GitHub, or paste the key into frontend JavaScript. The key must stay on the backend.

If you do not configure an API key, the website and domain checks still run, but the LLM explanation is skipped.

## Run the backend

In the VS Code terminal, make sure you are in the project root and the virtual environment is active. Then run:

```powershell
cd backend
python app.py
```

You should see Flask running at `http://127.0.0.1:5000`.

Keep this terminal open.

## Run the frontend

Open a **second** VS Code terminal. From the project root, run:

```powershell
cd frontend
python -m http.server 5500
```

Open this address in your browser:

```text
http://127.0.0.1:5500
```

## Test the backend directly (optional)

With Flask running, open a third terminal and run:

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:5000/analyze -Method Post -ContentType "application/json" -Body '{"company_name":"Example Company","website":"https://example.com","recruiter_email":"hr@example.com","offer_details":"Software engineering internship"}'
```

The example.com domain is for testing only; this does not endorse or verify any company.

## How LangGraph is used

`company_agent.py` defines a shared state (`CompanyState`) and four nodes:

- `website_check`
- `domain_comparison`
- `llm_review`
- `create_report`

The graph connects them from `START` to `END`. The Flask route calls `run_company_agent()`, which invokes the graph and returns the report.

## Troubleshooting

- `OPENAI_API_KEY is not configured`: check that `.env` is in the project root (same level as `requirements.txt`) and that the key name is exactly `OPENAI_API_KEY`.
- `ModuleNotFoundError`: activate `venv` and run `pip install -r requirements.txt` again.
- API authentication or quota error: check the API key and API billing/usage in your API account.
- Website check fails: some websites block automated requests, require browser JavaScript, or are temporarily unavailable. That is not proof of fraud.
- Port already in use: stop the other server or change the port in `app.py`.

## Next modules

After testing this company module, add separate LangGraph nodes/agents for:
- Recruiter verification
- Offer-letter analysis and document extraction
- Fraud-risk aggregation using your ML model


## Fast demo setup (Windows)

After installing Python, you can use the included batch files instead of typing all commands:

1. Double-click `setup.bat` once. Wait for it to finish.
2. Double-click `start_backend.bat`. Keep its window open.
3. Double-click `start_frontend.bat`. Keep its window open.
4. Open `http://127.0.0.1:5500` in Chrome.

The API key is optional for the basic demonstration. Without it, the LangGraph workflow still performs website and recruiter-email-domain checks; the LLM explanation step is skipped. Configure `.env` only if you already have an API key and time to test it.

### Presentation demo input

Use clearly labelled sample data, not a real person's details:

- Company name: Demo Technologies
- Website: https://example.com
- Recruiter email: hr@gmail.com
- Job details: Software engineering internship; monthly stipend mentioned.

This is deliberately sample input to demonstrate that a public email domain differs from the entered website domain. It is not a real fraud finding. Explain that the mismatch is a warning to verify independently, not proof of fraud.

### If the live app does not start

Do not claim a successful live verification. Show the architecture/workflow and explain that the prototype currently demonstrates website reachability and email-domain comparison. You can show the report from a successful test run or a screenshot you captured yourself.
