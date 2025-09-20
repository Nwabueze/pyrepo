# repo scaffold generator script
# run once to create initial folders & placeholder files

import os

folders = [
    "data/raw",
    "data/bronze",
    "data/silver",
    "data/gold",
    "notebooks",
    "src/config",
    "src/data",
    "src/features",
    "src/models",
    "src/evaluation",
    "src/serving",
    "src/utils",
    "tests",
    "docker",
]

files = {
    "README.md": "# Finance CRISP-DM Project\n\nEnd-to-end financial analytics project (Fraud, Risk, Investment).",
    "requirements.txt": "pandas\nnumpy\nscikit-learn\nimbalanced-learn\nxgboost\nlightgbm\nmlflow\nstreamlit\nfastapi\nuvicorn\nmatplotlib\nseaborn\nplotly\ngreat_expectations\npandera\n",
    "src/config/settings.yaml": "project: finance-crispdm\n",
    "docker/Dockerfile": "FROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nCMD [\"streamlit\", \"run\", \"src/serving/streamlit_app.py\"]\n",
    "src/serving/streamlit_app.py": "import streamlit as st\n\nst.title('Finance CRISP-DM Demo')\nst.write('Placeholder for fraud/risk/investment dashboards.')\n",
    "src/serving/fastapi_app.py": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get('/ping')\ndef ping():\n    return {'status': 'ok'}\n",
    "tests/test_placeholder.py": "def test_placeholder():\n    assert True\n",
}

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for path, content in files.items():
    with open(path, "w") as f:
        f.write(content)

print("Repo scaffold created.")

# C:\Users\DELL\Desktop\edu\Miva\200L\DTS 201 Introduction to Data Science\WEEK5-CRISP-DM-(WITH PROJECT)\Projects\CRISP-DM-Example\crisp\crisp11\Scripts\python.exe -m pip install --upgrade pip