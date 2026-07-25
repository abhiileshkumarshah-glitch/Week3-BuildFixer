# Build Fixer Agent with GitHub Actions

## Project Overview

This project implements an AI-assisted Build Fixer Agent integrated with GitHub Actions.

The system automatically analyzes failed CI builds, generates a build log, and provides suggested fixes. A human approval gate is included before completing the workflow.

---

## Architecture


Developer Push
|
v
GitHub Actions CI
|
v
Run Tests
|
v
Generate Build Log
|
v
Build Fixer Agent
|
v
Human Approval Gate
|
v
Complete


---

## Project Structure


Week3-Lab
│
├── .github
│ └── workflows
│ └── ci.yml
│
├── scripts
│ └── build_fixer_agent.py
│
├── tests
│
├── src
│
├── requirements.txt
│
└── README.md


---

## Features

- Automated CI pipeline using GitHub Actions
- Python test execution
- Build error log generation
- AI Build Fixer Agent analysis
- Suggested code fixes
- Human approval workflow gate

---

## Running Locally

Install dependencies:


pip install -r requirements.txt


Run tests:


pytest tests


Run Build Fixer Agent:


python scripts/build_fixer_agent.py


---

## GitHub Actions Workflow

The workflow performs:

1. Checkout repository
2. Setup Python environment
3. Install dependencies
4. Run tests
5. Upload build logs
6. Execute Build Fixer Agent
7. Wait for human approval

---

## Approval Environment

Environment:


agent-proposed


Required reviewer:


abhiileshkumarshah-glitch


---

## Result

The Build Fixer Agent successfully detects build issues, analyzes failures, and provides recommended fixes with human approval control.