# scoring_engine.py - Calculate scores
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class ScoringEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')
    
    def calculate_relevance_score(self, resume_text, job_description):
        """Calculate relevance score using TF-IDF and cosine similarity"""
        documents = [resume_text, job_description]
        tfidf_matrix = self.vectorizer.fit_transform(documents)
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        relevance_score = float(similarity[0][0] * 100)
        return round(relevance_score, 2)
    
    def calculate_skills_match(self, resume_skills, required_skills):
        """Calculate percentage of required skills found"""
        if not required_skills:
            return 0
        
        required_skills_lower = [skill.lower() for skill in required_skills]
        resume_skills_lower = [skill.lower() for skill in resume_skills]
        
        matched_skills = 0
        for required_skill in required_skills_lower:
            for resume_skill in resume_skills_lower:
                if required_skill in resume_skill or resume_skill in required_skill:
                    matched_skills += 1
                    break
        
        skill_match_percentage = (matched_skills / len(required_skills)) * 100
        return round(skill_match_percentage, 2)
    
    def calculate_experience_score(self, candidate_years, required_years):
        """Calculate experience score"""
        if required_years <= 0:
            return 100
        
        experience_ratio = candidate_years / required_years
        experience_score = min(experience_ratio * 100, 100)
        
        if candidate_years < required_years:
            experience_score = experience_score * 0.7
        
        return round(experience_score, 2)
    
    def calculate_composite_score(self, relevance_score, skills_match, experience_score):
        """Calculate weighted composite score"""
        weights = {
            'relevance': 0.50,
            'skills': 0.30,
            'experience': 0.20
        }
        
        composite_score = (
            relevance_score * weights['relevance'] +
            skills_match * weights['skills'] +
            experience_score * weights['experience']
        )
        
        return round(composite_score, 2)
    
    def generate_reasoning(self, relevance_score, skills_match, experience_score, 
                          skills_found, required_skills):
        """Generate human-readable reasoning"""
        reasoning_parts = []
        
        if relevance_score > 70:
            reasoning_parts.append(f"Strong content relevance ({relevance_score}%)")
        elif relevance_score > 50:
            reasoning_parts.append(f"Moderate content relevance ({relevance_score}%)")
        else:
            reasoning_parts.append(f"Low content relevance ({relevance_score}%)")
        
        if skills_match > 80:
            reasoning_parts.append(f"Excellent skill match ({skills_match}%) with {len(skills_found)} skills")
        elif skills_match > 50:
            reasoning_parts.append(f"Good skill match ({skills_match}%) with {len(skills_found)} skills")
        else:
            reasoning_parts.append(f"Limited skill match ({skills_match}%)")
        
        if experience_score > 80:
            reasoning_parts.append(f"Strong experience level ({experience_score}%)")
        elif experience_score > 50:
            reasoning_parts.append(f"Adequate experience level ({experience_score}%)")
        else:
            reasoning_parts.append(f"Experience below requirement ({experience_score}%)")
        
        return ". ".join(reasoning_parts)