import re
import openai
from config import Config


class JobAnalyzer:
    def __init__(self):
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)

    def analyze(self, job_desc, cv_text):
        try:
            prompt = self._create_enhanced_prompt(job_desc, cv_text)

            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[{
                    "role": "system",
                    "content": "You are a recruitment specialist. Analyze the skills in the CV in detail."
                }, {
                    "role": "user",
                    "content": prompt
                }],
                temperature=0,
                max_tokens=2000
            )

            analysis = response.choices[0].message.content
            return {
                "analysis": analysis,
                "score": self._extract_enhanced_score(analysis)
            }

        except Exception as e:
            raise Exception(f"Analysis failed: {str(e)}")

    def _create_enhanced_prompt(self, job_desc, cv_text):
        return f"""
        Analyze the following CV and calculate the skill match rate:

        **Job Requirements:**
        {job_desc if job_desc else 'Python, Teamwork, Problem Solving'}

        **Candidate CV:**
        {cv_text}

        **Analysis Format:**
        1. Technical Skill Match Rate (%)
        2. Experience Compatibility
        3. Missing Skills
        4. Recommended Development Areas

        **Important Notes:** 
        - Give weighted scores for core skills (like Python)
        - Consider similar technologies (PySpark → Python)
        - Ignore superficial matches
        """

    def _extract_enhanced_score(self, text):
        match = re.search(r'(\d{1,3})%', text.replace(',', ''))
        if match:
            score = int(match.group(1))
            return min(max(score, 0), 100)
        return 50