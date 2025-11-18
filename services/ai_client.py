import os
from openai import OpenAI

class AIClient:
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY', '')
        self.client = OpenAI(api_key=api_key) if api_key else None
        self.enabled = bool(api_key)
    
    def optimize_resume(self, resume_text, job_description):
        """Use AI to optimize resume content"""
        
        if not self.enabled:
            # Return None if AI is not configured
            return None
        
        try:
            system_prompt = """You are a professional resume optimization engine.
Your job is to take a candidate resume and tailor it to a specific job description.

Follow strict rules:
- Add missing skills required by the job
- Strengthen bullet points with metrics, outcomes, and responsibilities
- Add quantifiable statements (e.g., 98%, 35%, 2M records/day)
- Generate an ATS-friendly, clean, professional resume
- Do not hallucinate irrelevant technologies
- Always keep content realistic, measurable, and job-aligned
- Start bullet points with strong action verbs
- Focus on achievements and impact, not just duties

Return a rewritten full resume with improved bullets, added job-specific skills, quantifiable achievements, and enhanced wording."""

            user_prompt = f"""Resume:
{resume_text}

Job Description:
{job_description}

Return a rewritten full resume with improved bullets, added job-specific skills, quantifiable achievements, and enhanced wording."""

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"AI optimization failed: {str(e)}")
            return None
