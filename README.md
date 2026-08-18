# Week 1 Python Warmup

This repository contains my Week 1 exercises for the AI Engineer Career Pivot Program. The exercises focus on Python type hints, Pydantic data validation, asynchronous programming, and basic Git workflow.

## Contents

### 1. Pydantic Kata

`pydantic_kata.py` contains three Pydantic models based on private equity and investment analysis use cases:

* `DueDiligenceFinding` — structures and validates due diligence findings, including risk level, evidence, financial impact, and recommendation.
* `InvestmentAnalysis` — structures an investment analysis including entry valuation, investment amount, expected IRR, expected MOIC, investment thesis, key risk, and recommendation.
* `BenchmarkingResult` — structures benchmarking results by comparing a target company's metric against a benchmark.

Each model includes field constraints and examples of both valid and invalid payloads to demonstrate Pydantic validation.

### 2. Async Kata

`async_kata.py` simulates fetching results from 10 different sources concurrently.

The exercise uses `asyncio.Semaphore(3)` to limit concurrency to a maximum of three tasks at the same time. Timestamps are printed for each task to demonstrate that the concurrency limit is working.

## Setup

This project requires Python 3.12 or later and uses `uv` for the virtual environment and package management.

Create and activate the virtual environment:

```powershell
uv venv
.venv\Scripts\activate
```

Install the required packages:

```powershell
uv pip install pydantic python-dotenv
```

## Running the Exercises

Run the Pydantic exercise:

```powershell
python pydantic_kata.py
```

Run the async exercise:

```powershell
python async_kata.py
```

## Setup Experience

The main challenge I encountered during setup was understanding the difference between the project folder, virtual environment, terminal, and project files. I initially created and initialized some files in the wrong location and also tried to enter `.gitignore` rules directly into PowerShell. I learned how the virtual environment isolates project dependencies, how `.gitignore` prevents local or sensitive files from being tracked by Git, and how to check the current repository state using `git status`. I also became more comfortable with creating meaningful commits and working with separate Git branches.