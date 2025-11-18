import re

class JDAnalyzer:
    def analyze(self, job_description):
        """Analyze job description to extract key requirements"""
        
        return {
            'raw_text': job_description,
            'required_skills': self._extract_skills(job_description),
            'responsibilities': self._extract_responsibilities(job_description),
            'tools_technologies': self._extract_tools(job_description),
            'action_verbs': self._extract_action_verbs(job_description)
        }
    
    def _extract_skills(self, text):
        """Extract technical skills and requirements"""
        # Common technical skills patterns
        skill_keywords = [
            'Python', 'Java', 'JavaScript', 'TypeScript', 'React', 'Angular', 'Vue',
            'Node.js', 'Django', 'Flask', 'Spring', 'AWS', 'Azure', 'GCP',
            'Docker', 'Kubernetes', 'CI/CD', 'Git', 'SQL', 'NoSQL', 'MongoDB',
            'PostgreSQL', 'MySQL', 'Redis', 'Kafka', 'RabbitMQ', 'REST', 'GraphQL',
            'Microservices', 'Machine Learning', 'AI', 'Data Science', 'TensorFlow',
            'PyTorch', 'Pandas', 'NumPy', 'Scikit-learn', 'Agile', 'Scrum',
            'Jenkins', 'Terraform', 'Ansible', 'Linux', 'Bash', 'PowerShell'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in skill_keywords:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return found_skills
    
    def _extract_responsibilities(self, text):
        """Extract key responsibilities"""
        lines = text.split('\n')
        responsibilities = []
        
        for line in lines:
            line = line.strip()
            # Look for bullet points or numbered items
            if line.startswith(('•', '-', '*', '●')) or re.match(r'^\d+\.', line):
                responsibilities.append(line.lstrip('•-*●0123456789. '))
        
        return responsibilities[:10]  # Top 10 responsibilities
    
    def _extract_tools(self, text):
        """Extract tools and technologies"""
        tool_patterns = [
            r'\b(?:AWS|Azure|GCP|Google Cloud)\b',
            r'\b(?:Docker|Kubernetes|K8s)\b',
            r'\b(?:Jenkins|CircleCI|Travis|GitLab CI)\b',
            r'\b(?:Terraform|Ansible|Chef|Puppet)\b',
            r'\b(?:MongoDB|PostgreSQL|MySQL|Redis|Cassandra)\b',
            r'\b(?:Kafka|RabbitMQ|ActiveMQ)\b'
        ]
        
        tools = []
        for pattern in tool_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            tools.extend(matches)
        
        return list(set(tools))
    
    def _extract_action_verbs(self, text):
        """Extract strong action verbs from JD"""
        action_verbs = [
            'develop', 'build', 'design', 'implement', 'create', 'manage',
            'lead', 'optimize', 'improve', 'architect', 'deploy', 'maintain',
            'collaborate', 'drive', 'deliver', 'scale', 'automate', 'integrate'
        ]
        
        found_verbs = []
        text_lower = text.lower()
        
        for verb in action_verbs:
            if verb in text_lower:
                found_verbs.append(verb)
        
        return found_verbs
