# Prompt Engineering Lab

This repository contains my work for the Prompt Engineering Lab.

## Folder structure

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
    ├── sentiment_v1_15.csv
    ├── product_v1_15.csv
    ├── extraction_v1_15.csv
    └── final_comparison.csv
```

## Files

- `.env`: stores local environment variables and secrets that stay on my machine.
- `.gitignore`: prevents `.env`, virtual environment files, and temporary files from being committed.
- `README.md`: explains what each file is and how I run the lab.
- `codex.md`: tells the agent that the README should explain what each file is about.
- `example.md`: contains the prompt I use with the agent.
- `lab_summary.md`: one required paragraph summarizing what I tried, what improved, and what I would change.
- `requirements.txt`: Python dependencies used in the lab.
- `prompt_engineering_lab.ipynb`: main notebook with prompts, testing, failure analysis, and results.
- `src/helpers.py`: reusable helper functions for API calls and repeated runs.
- `src/evaluation.py`: validation and consistency helper functions.
- `outputs/`: saved CSV exports from prompt runs and final comparisons.

## How I run the lab

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

I keep `OPENAI_API_KEY` in `.env`.
If you have not created that file yet, the notebook will prompt you for the key the first time you run the setup cell.
