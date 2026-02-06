class AnswerEvaluator:
    """
    Evaluates candidate's interview answers using LLM.
    """
    def __init__(self, llm_client):
        self.llm = llm_client

    def evaluate_answer(self, question, answer):
        """
        Evaluates a single answer and returns a score and feedback.
        """
        system_prompt = (
            "You are an expert Interview Evaluator. "
            "Evaluate the candidate's answer based on clarity, technical accuracy, and depth. "
            "Return STRICTLY a JSON object with keys: 'score' (0-10), 'strengths' (list of strings), "
            "'weaknesses' (list of strings), and 'suggestions' (list of strings)."
        )

        user_prompt = (
            f"Question: {question['text']}\n"
            f"Candidate Answer: {answer}\n\n"
            "Evaluate this answer."
        )

        # print(f"  (Evaluating answer for: {question['text'][:30]}...)") # Optional verbose log
        return self.llm.get_json_completion(system_prompt, user_prompt)
