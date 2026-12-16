# Campus Student Help Desk

An AI-powered student help desk that answers student questions using official Northfield Institute PDF documents. It retrieves relevant information, generates document-based answers, and provides source citations.

## Features

- Extracts text from PDF documents.
- Splits documents into smaller chunks for retrieval.
- Uses TF-IDF to retrieve relevant document sections.
- Answers questions using retrieved document content.
- Provides source citations with document names and page numbers.
- Handles unsupported questions with an "I don't know" response.
- Evaluates answer accuracy and source correctness.

## Technologies Used

- Python 3.10+
- Gemini API
- PyMuPDF
- Scikit-learn
- TF-IDF
- python-dotenv

## Project Structure

```text
genai-nexus-m2-capstone-meenal/
│
├── helpdesk/
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── retriever.py
│   └── pipeline.py
│
├── eval/
│   ├── test_set.json
│   └── experiments.md
│
├── data/
│   └── campus_capstone_pack/
│
├── ask.py
├── run_questions.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Meenal302006/genai-nexus-m2-capstone-meenal.git
```

2. Open the project folder:

```bash
cd genai-nexus-m2-capstone-meenal
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep your actual API key private. Do not upload `.env` to GitHub.

## Running the Project

Start the interactive student help desk:

```bash
python ask.py
```

Enter a question about the institute documents and view the generated answer with its sources.

## Running Evaluation

Generate answers for the supplied sample questions:

```bash
python run_questions.py data/campus_capstone_pack/questions/sample_questions.json results.json
```

Run the evaluation script:

```bash
python data/campus_capstone_pack/score.py data/campus_capstone_pack/questions/sample_questions.json results.json
```

## Evaluation

The project uses a test set to evaluate:

- Answer correctness.
- Source citation correctness.
- Correct handling of questions that cannot be answered from the documents.

Evaluation results and experiments are documented in `eval/experiments.md`.

## Limitations

- Answers depend on the information available in the supplied PDF documents.
- Retrieval may return relevant-looking content even when the answer is not present.
- The system should decline questions when supporting evidence cannot be found.
- Gemini API availability and usage limits may affect answer generation.

## Project Status

Development and evaluation in progress.
