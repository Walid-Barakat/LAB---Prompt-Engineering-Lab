# Prompt Engineering Lab — Advanced Template Guide

This guide shows how I organize my lab on VS Code on my Mac and how I keep the work aligned with the lab requirements.

## My folder

```text
prompt-engineering-lab/
├── .env
├── .gitignore
├── README.md
├── codex.md
├── example.md
├── lab_summary.md
├── requirements.txt
├── prompt_engineering_lab.ipynb
├── src/
│   ├── helpers.py
│   └── evaluation.py
└── outputs/
```

## How I set up my environment

```bash
mkdir prompt-engineering-lab
cd prompt-engineering-lab
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install openai python-dotenv pandas jupyter ipykernel
pip freeze > requirements.txt
code .
```

Then in VS Code I select `.venv/bin/python` as my interpreter.

## How I store the API key

I keep the key in `.env`.

```bash
OPENAI_API_KEY=my_key_here
MODEL_NAME=gpt-4.1-mini
```

## How I fulfill the lab requirements

- notebook named `prompt_engineering_lab.ipynb`
- three tasks: sentiment, product description, data extraction
- v1, v2, and v3 prompts for each task
- repeated tests at 5, 10, and 15 runs
- failure analysis
- final comparison table
- `lab_summary.md` at the repo root
- GitHub repository with only lab files

## How I send the lab to GitHub

```bash
git init
git add .
git commit -m "Initial lab commit"
git branch -M main
git remote add origin YOUR_REPO_URL
git push -u origin main
```
