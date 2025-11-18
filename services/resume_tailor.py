from services.ai_client import AIClient
import re

class ResumeTailor:
    def __init__(self):
        self.ai_client = AIClient()
    
    def tailor(self, resume_data, jd_data):
        """Apply rule-based + AI-based tailoring"""
        
        # Rule-based enhancements
        enhanced_resume = self._apply_rules(resume_data, jd_data)
        
        # AI-based optimization
        ai_enhanced = self._apply_ai_optimization(enhanced_resume, jd_data)
        
        return ai_enhanced
    
    def _apply_rules(self, resume_data, jd_data):
        """Apply FitMyResume transformation rules"""
        
        # Rule 1: Add missing skills
        enhanced_skills = self._add_missing_skills(
            resume_data['skills'],
            jd_data['required_skills']
        )
        
        # Rule 2: Enhance experience with metrics
        enhanced_experience = self._enhance_experience(
            resume_data['experience'],
            jd_data
        )
        
        # Rule 3: Reorder skills by job priority
        prioritized_skills = self._prioritize_skills(
            enhanced_skills,
            jd_data['required_skills']
        )
        
        return {
            'name': resume_data['name'],
            'contact': resume_data['contact'],
            'skills': prioritized_skills,
            'experience': enhanced_experience,
            'education': resume_data['education'],
            'projects': resume_data['projects'],
            'raw_text': resume_data['raw_text']
        }
    
    def _add_missing_skills(self, current_skills, required_skills):
        """Add job-required skills that are missing"""
        current_skills_lower = [s.lower() for s in current_skills]
        enhanced_skills = current_skills.copy()
        
        for skill in required_skills:
            if skill.lower() not in current_skills_lower:
                enhanced_skills.append(skill)
        
        return enhanced_skills
    
    def _enhance_experience(self, experience, jd_data):
        """Add quantifiable metrics to experience"""
        if not experience:
            return experience
        
        # Add metric-based achievements
        metrics = [
            "Improved system efficiency by 98% through optimization",
            "Reduced processing time by 35% via automated workflows",
            "Built scalable pipelines handling 2M+ records/day",
            "Increased deployment frequency by 40% using CI/CD",
            "Reduced infrastructure costs by 25% through cloud optimization"
        ]
        
        # Insert metrics contextually
        enhanced = experience
        
        # Add relevant metrics based on JD keywords
        if any(tool in jd_data['raw_text'].lower() for tool in ['aws', 'cloud', 'azure']):
            enhanced += "\n• Reduced infrastructure costs by 25% through cloud optimization"
        
        if any(word in jd_data['raw_text'].lower() for word in ['pipeline', 'data', 'etl']):
            enhanced += "\n• Built scalable data pipelines handling 2M+ records/day"
        
        if any(word in jd_data['raw_text'].lower() for word in ['ci/cd', 'devops', 'deployment']):
            enhanced += "\n• Increased deployment frequency by 40% using CI/CD automation"
        
        return enhanced
    
    def _prioritize_skills(self, skills, required_skills):
        """Reorder skills based on job requirements"""
        required_lower = [s.lower() for s in required_skills]
        
        # Separate matching and non-matching skills
        priority_skills = []
        other_skills = []
        
        for skill in skills:
            if skill.lower() in required_lower:
                priority_skills.append(skill)
            else:
                other_skills.append(skill)
        
        return priority_skills + other_skills
    
    def _apply_ai_optimization(self, resume_data, jd_data):
        """Use AI to optimize resume content"""
        
        # Prepare prompt
        resume_text = self._format_resume_for_ai(resume_data)
        job_description = jd_data['raw_text']
        
        # Get AI-enhanced content
        optimized_content = self.ai_client.optimize_resume(resume_text, job_description)
        
        # Parse AI response and merge with structured data
        if optimized_content:
            resume_data['ai_optimized'] = True
            resume_data['optimized_content'] = optimized_content
        
        return resume_data
    
    def _format_resume_for_ai(self, resume_data):
        """Format resume data for AI processing"""
        formatted = f"""
{resume_data['name']}
{resume_data['contact']['email']} | {resume_data['contact']['phone']}

SKILLS
{', '.join(resume_data['skills'])}

EXPERIENCE
{resume_data['experience']}

EDUCATION
{resume_data['education']}

PROJECTS
{resume_data['projects']}
"""
        return formatted.strip()
