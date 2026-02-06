import json

class QuestionGenerator:
    """
    Generates interview questions based on candidate's resume.
    """
    def __init__(self, llm_client):
        self.llm = llm_client

    def generate_questions(self, resume_text, num_questions=5):
        """
        Generates a list of interview questions.
        """
        system_prompt = (
            "You are a Senior Technical Interviewer for a software engineering role. "
            "Your goal is to assess a candidate based on their resume. "
            "Generate a mix of technical, behavioral, and problem-solving questions. "
            "Return the output STRICTLY as a JSON object with a key 'questions', which is a list of objects. "
            "Each object must have 'id', 'type', and 'text'."
        )

        user_prompt = (
            f"Here is the candidate's resume:\n\n{resume_text}\n\n"
            f"Generate {num_questions} relevant interview questions based on the skills and experience listed. "
            "Make them challenging but fair."
        )

        print("Thinking... Generating questions based on your resume...")
        
        response_json = self.llm.get_json_completion(system_prompt, user_prompt)
        
        # Validation/Fallback
        if "questions" not in response_json:
            # Fallback for parsing errors
            return [
                {"id": 1, "type": "general", "text": "Tell me about your experience with Python."},
                {"id": 2, "type": "general", "text": "What was the most challenging project you worked on?"}
            ]
            
        return response_json["questions"]
