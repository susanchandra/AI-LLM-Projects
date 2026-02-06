#  AI Interview Assistant

A Python-based tool that conducts technical interviews dynamically based on your resume.

## Features
- **Resume Parsing**: Reads your `resume.txt` to understand your skills.
- **Dynamic Question Generation**: Uses OpenAI to tailor questions to your experience.
- **Interactive CLI**: Simulates a real chat interview experience.
- **AI Evaluation**: Provides instant feedback, scoring, and improvement tips for every answer.

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   Create a `.env` file in this directory and add your OpenAI key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```
   *(Note: If no key is provided, the system runs in a "Mock Mode" for testing purposes).*

3. **Prepare Resume**
   Edit `resume.txt` and paste your actual resume content.

## Usage

Run the interview assistant:
```bash
python -m interview_assistant.main
```

## Architecture
- `llm_client.py`: Handles communication with the LLM (abstracted for modularity).
- `generator.py`: "The Interviewer" - Prompts the LLM to create questions.
- `evaluator.py`: "The Grader" - Prompts the LLM to score answers.
- `main.py`: The CLI application loop.

## Design Decisions
- **Modularity**: Separation of concerns allows swapping out the LLM backend or Resume Parser easily.
- **Prompt Engineering**: 
    - *Generation*: We ask for JSON output to strictly structure the questions.
    - *Evaluation*: We adopt a "Senior Engineer" persona to ensure feedback is constructive and technical.

### Author 
B.Susan chandra
IIITDM KANCHEEPURAM

