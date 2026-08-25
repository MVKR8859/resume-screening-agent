# resume_parser.py - Extract text from resumes
import PyPDF2
import docx
import os
import re

class ResumeParser:
    def __init__(self):
        self.skills_keywords = [
            'python', 'java', 'javascript', 'react', 'angular',
            'sql', 'nosql', 'mongodb', 'postgresql', 'mysql',
            'aws', 'azure', 'docker', 'kubernetes', 'jenkins',
            'machine learning', 'ai', 'data science', 'analytics',
            'leadership', 'project management', 'agile', 'scrum'
        ]
    
    def parse_resume(self, file_path):
        """Extract text from resume based on file type"""
        file_extension = os.path.splitext(file_path)[1].lower()
        
        if file_extension == '.pdf':
            return self._parse_pdf(file_path)
        elif file_extension == '.docx':
            return self._parse_docx(file_path)
        elif file_extension == '.txt':
            return self._parse_text(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def _parse_pdf(self, file_path):
        """Extract text from PDF"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error parsing PDF {file_path}: {e}")
        return text
    
    def _parse_docx(self, file_path):
        """Extract text from DOCX"""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text
        except Exception as e:
            print(f"Error parsing DOCX {file_path}: {e}")
            return ""
    
    def _parse_text(self, file_path):
        """Extract text from TXT"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"Error parsing TXT {file_path}: {e}")
            return ""
    
    def extract_skills(self, text):
        """Extract skills from text using keyword matching"""
        text_lower = text.lower()
        found_skills = []
        for skill in self.skills_keywords:
            if skill in text_lower:
                found_skills.append(skill)
        return found_skills
    
    def extract_experience_years(self, text):
        """Extract years of experience from text"""
        patterns = [
            r'(\d+)\+?\s*(?:years|yrs?)\s+of\s+experience',
            r'experience\s*:?\s*(\d+)\+?\s*(?:years|yrs?)',
            r'(\d+)\+?\s*(?:years|yrs?)\s+experience'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text.lower())
            if match:
                return int(match.group(1))
        
        # Fallback: look for years in work history
        years = 0
        year_pattern = r'(19|20)\d{2}'
        matches = re.findall(year_pattern, text)
        if matches:
            years = len(set(matches)) // 2
        
        return years
    
    def extract_education(self, text):
        """Extract education information"""
        education_keywords = ['bachelor', 'master', 'phd', 'b.sc', 'm.sc', 
                            'b.tech', 'm.tech', 'mba']
        text_lower = text.lower()
        education = []
        
        for keyword in education_keywords:
            if keyword in text_lower:
                sentences = text.split('.')
                for sentence in sentences:
                    if keyword in sentence.lower():
                        education.append(sentence.strip())
                        break
        
        return education[:3]