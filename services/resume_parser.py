import pdfplumber
import re

class ResumeParser:
    def parse(self, pdf_path):
        """Extract and structure resume content from PDF"""
        try:
            text = self._extract_text(pdf_path)
            
            return {
                'raw_text': text,
                'name': self._extract_name(text),
                'contact': self._extract_contact(text),
                'skills': self._extract_skills(text),
                'experience': self._extract_experience(text),
                'education': self._extract_education(text),
                'projects': self._extract_projects(text)
            }
        except Exception as e:
            raise Exception(f"Failed to parse resume: {str(e)}")
    
    def _extract_text(self, pdf_path):
        """Extract raw text from PDF"""
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text.strip()
    
    def _extract_name(self, text):
        """Extract candidate name (first line typically)"""
        lines = text.split('\n')
        return lines[0].strip() if lines else "Candidate Name"
    
    def _extract_contact(self, text):
        """Extract contact information"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        
        email = re.search(email_pattern, text)
        phone = re.search(phone_pattern, text)
        
        return {
            'email': email.group(0) if email else '',
            'phone': phone.group(0) if phone else ''
        }
    
    def _extract_skills(self, text):
        """Extract skills section"""
        skills_pattern = r'(?:SKILLS|TECHNICAL SKILLS|CORE COMPETENCIES)(.*?)(?=\n[A-Z]{2,}|\Z)'
        match = re.search(skills_pattern, text, re.IGNORECASE | re.DOTALL)
        
        if match:
            skills_text = match.group(1).strip()
            # Split by common delimiters
            skills = re.split(r'[,•\n|]', skills_text)
            return [s.strip() for s in skills if s.strip() and len(s.strip()) > 2]
        
        return []
    
    def _extract_experience(self, text):
        """Extract work experience section"""
        exp_pattern = r'(?:EXPERIENCE|WORK EXPERIENCE|PROFESSIONAL EXPERIENCE)(.*?)(?=\n(?:EDUCATION|PROJECTS|SKILLS)|\Z)'
        match = re.search(exp_pattern, text, re.IGNORECASE | re.DOTALL)
        
        if match:
            return match.group(1).strip()
        
        return ""
    
    def _extract_education(self, text):
        """Extract education section"""
        edu_pattern = r'(?:EDUCATION)(.*?)(?=\n[A-Z]{2,}|\Z)'
        match = re.search(edu_pattern, text, re.IGNORECASE | re.DOTALL)
        
        if match:
            return match.group(1).strip()
        
        return ""
    
    def _extract_projects(self, text):
        """Extract projects section"""
        proj_pattern = r'(?:PROJECTS)(.*?)(?=\n[A-Z]{2,}|\Z)'
        match = re.search(proj_pattern, text, re.IGNORECASE | re.DOTALL)
        
        if match:
            return match.group(1).strip()
        
        return ""
