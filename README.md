# Quant Interview Prep

This repo is a self-contained practice environment for quant and energy-market analytics interviews.

The project is built around synthetic hourly power-market data and is meant to feel realistic enough for interview prep without depending on any proprietary systems, live APIs, or private databases. The emphasis is practical: pandas work, SQL-style analysis, time-series feature engineering, simple forecasting, and clear business interpretation.

## What is here

- `data/` contains the training dataset, node metadata, a fake API response, and a data dictionary.
- `notebooks/01_questions.ipynb` is the main practice notebook with 50 interview-style questions.
- `notebooks/02_solutions.ipynb` contains full worked solutions.
- `notebooks/03_grading_bot.ipynb` runs the deterministic grader.
- `notebooks/04_blank_rebuild_from_memory.ipynb` is the memory-rebuild drill.
- `grading/` contains the grader, expected outputs, and scoring rubric.
- `stat_forecasting_interview_addon/` adds a second study track focused on statistics, forecasting concepts, and interview explanations.

## Who this is for

This is aimed at someone preparing for roles like:

- Quantitative Power Analyst
- Energy Trading Quant Analyst
- Power market data / forecasting analyst

It is especially useful if you want structured practice but do not want to spend your prep time wiring up infrastructure.

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook
```

Then open:

- `notebooks/01_questions.ipynb` for the main practice set
- `notebooks/03_grading_bot.ipynb` to score your work
- `stat_forecasting_interview_addon/notebooks/01_stat_forecasting_questions.ipynb` for the forecasting add-on

## Project Notes

- The dataset is synthetic.
- The market structure and variable design were inspired by real-world power-market workflows, but the files in this repo are self-contained.
- No live credentials, private API calls, or external database connections are required.

## GitHub Readiness

This project is safe to publish as a portfolio or study repo if you keep the scope to the `quant_interview_prep/` folder and the included generator scripts. The notebooks are unexecuted, the dataset is synthetic, and the repo does not rely on local secrets to run.
