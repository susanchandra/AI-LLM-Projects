import sys
import time
from colorama import init, Fore, Style
from interview_assistant.llm_client import LLMClient
from interview_assistant.resume_parser import ResumeParser
from interview_assistant.generator import QuestionGenerator
from interview_assistant.evaluator import AnswerEvaluator

# Initialize colorama
init(autoreset=True)

def type_print(text, delay=0.01, color=Fore.WHITE):
    """Effect to print text like a typewriter."""
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)

def main():
    print(Fore.CYAN + "\n===========================================")
    print(Fore.CYAN + "      🤖 AI INTERVIEW ASSISTANT 🤖")
    print(Fore.CYAN + "===========================================\n")

    # 1. Initialize Components
    print(Fore.YELLOW + "[*] Initializing AI systems...")
    llm = LLMClient() 
    parser = ResumeParser("resume.txt")
    generator = QuestionGenerator(llm)
    evaluator = AnswerEvaluator(llm)

    # 2. Parse Resume
    print(Fore.YELLOW + "[*] Reading resume...")
    try:
        resume_text = parser.get_text()
        print(Fore.GREEN + f"    Successfully loaded resume ({len(resume_text)} chars).")
    except Exception as e:
        print(Fore.RED + f"Error reading resume: {e}")
        return

    # 3. Generate Questions
    print(Fore.YELLOW + "[*] Analyzing profile and designing interview questions...")
    questions = generator.generate_questions(resume_text, num_questions=3) # Keeping it to 3 for demo
    print(Fore.GREEN + f"    Prepared {len(questions)} questions.\n")

    input(Fore.MAGENTA + "Press Enter to start the interview...")
    print("\n")

    total_score = 0
    scores_count = 0

    # 4. Interview Loop
    for i, q in enumerate(questions, 1):
        type_print(f"Question {i}/{len(questions)}:", color=Fore.CYAN)
        type_print(f"{q['text']}", delay=0.02, color=Fore.WHITE)
        
        print(Fore.YELLOW + "\nYour Answer (type below):")
        user_answer = input("> ")

        if not user_answer.strip():
            print(Fore.RED + "No answer provided. Moving on...")
            continue

        print(Fore.BLUE + "\nEvaluating your answer...\n")
        feedback = evaluator.evaluate_answer(q, user_answer)

        # 5. Display Feedback
        score = feedback.get('score', 0)
        total_score += score
        scores_count += 1
        
        print(f"Score: {score}/10")
        print(f"Strengths: {', '.join(feedback.get('strengths', []))}")
        print(f"Weaknesses: {', '.join(feedback.get('weaknesses', []))}")
        print(f"Suggestion: {', '.join(feedback.get('suggestions', []))}")
        
        print(Fore.CYAN + "-" * 40 + "\n")
        time.sleep(1)

    # 6. Final Summary
    avg_score = total_score / scores_count if scores_count > 0 else 0
    print(Fore.MAGENTA + "===========================================")
    print(Fore.MAGENTA + f"INTERVIEW COMPLETE! Final Score: {avg_score:.1f}/10")
    if avg_score > 7:
        print(Fore.GREEN + "Result: GREAT JOB! You show strong competency.")
    elif avg_score > 4:
        print(Fore.YELLOW + "Result: GOOD. Some areas need improvement.")
    else:
        print(Fore.RED + "Result: NEEDS IMPROVEMENT. Focus on the suggestions above.")
    print(Fore.MAGENTA + "===========================================")

if __name__ == "__main__":
    main()
