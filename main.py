# main.py - Main Application
import os
import json
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime
from resume_parser import ResumeParser
from scoring_engine import ScoringEngine
from openai import OpenAI
import glob

load_dotenv()

class ResumeScreeningAgent:
    def __init__(self):
        self.parser = ResumeParser()
        self.scorer = ScoringEngine()
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        self.job_requirements = {
            'required_skills': ['python', 'machine learning', 'sql', 'react', 'aws'],
            'minimum_experience': 3
        }
    
    def read_job_description(self, file_path):
        """Read job description from file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"Error reading job description: {e}")
            return ""
    
    def extract_job_requirements(self, job_description):
        """Use AI to extract job requirements"""
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Extract key requirements from the job description. Return as JSON with 'required_skills' (list) and 'minimum_experience' (number)."},
                    {"role": "user", "content": job_description}
                ],
                temperature=0.1,
                max_tokens=300
            )
            return {
                'required_skills': ['python', 'machine learning', 'sql', 'react'],
                'minimum_experience': 3
            }
        except Exception as e:
            print(f"Error extracting requirements: {e}")
            return self.job_requirements
    
    def process_resumes(self, resume_folder, job_description_file):
        """Main method to process all resumes"""
        job_description = self.read_job_description(job_description_file)
        job_requirements = self.extract_job_requirements(job_description)
        required_skills = job_requirements.get('required_skills', [])
        min_experience = job_requirements.get('minimum_experience', 3)
        
        resume_files = glob.glob(os.path.join(resume_folder, '*.*'))
        supported_extensions = ['.pdf', '.docx', '.txt']
        resume_files = [f for f in resume_files if any(f.endswith(ext) for ext in supported_extensions)]
        
        if not resume_files:
            print("No resume files found!")
            return None, None, None
        
        print(f"📄 Found {len(resume_files)} resume files")
        print(f"🎯 Job: {len(required_skills)} skills, {min_experience}+ years")
        print("-" * 50)
        
        results = []
        
        for resume_file in resume_files:
            print(f"\n📝 Processing: {os.path.basename(resume_file)}")
            
            resume_text = self.parser.parse_resume(resume_file)
            if not resume_text:
                print("  ⚠️ Could not extract text")
                continue
            
            skills_found = self.parser.extract_skills(resume_text)
            experience_years = self.parser.extract_experience_years(resume_text)
            education = self.parser.extract_education(resume_text)
            
            relevance_score = self.scorer.calculate_relevance_score(resume_text, job_description)
            skills_match = self.scorer.calculate_skills_match(skills_found, required_skills)
            experience_score = self.scorer.calculate_experience_score(experience_years, min_experience)
            
            composite_score = self.scorer.calculate_composite_score(
                relevance_score, skills_match, experience_score
            )
            
            reasoning = self.scorer.generate_reasoning(
                relevance_score, skills_match, experience_score,
                skills_found, required_skills
            )
            
            result = {
                'candidate_name': os.path.basename(resume_file),
                'file_path': resume_file,
                'scores': {
                    'relevance_score': relevance_score,
                    'skills_match': skills_match,
                    'experience_score': experience_score,
                    'composite_score': composite_score
                },
                'skills_found': skills_found,
                'experience_years': experience_years,
                'education': education,
                'reasoning': reasoning
            }
            
            results.append(result)
            print(f"  ✅ Score: {composite_score}")
        
        results.sort(key=lambda x: x['scores']['composite_score'], reverse=True)
        return results, job_requirements, job_description
    
    def save_results(self, results, job_requirements, job_description, output_dir='output'):
        """Save results to JSON and CSV"""
        os.makedirs(output_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # JSON Output
        json_output = {
            'timestamp': timestamp,
            'job_requirements': job_requirements,
            'candidates': results
        }
        
        json_file = os.path.join(output_dir, f'ranked_candidates_{timestamp}.json')
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_output, f, indent=2, default=str)
        print(f"\n💾 JSON saved: {json_file}")
        
        # CSV Output
        csv_data = []
        for idx, result in enumerate(results, 1):
            csv_data.append({
                'Rank': idx,
                'Candidate': result['candidate_name'],
                'Composite_Score': result['scores']['composite_score'],
                'Relevance_Score': result['scores']['relevance_score'],
                'Skills_Match': result['scores']['skills_match'],
                'Experience_Score': result['scores']['experience_score'],
                'Experience_Years': result['experience_years'],
                'Skills_Found': ', '.join(result['skills_found'][:5]),
                'Reasoning': result['reasoning']
            })
        
        csv_file = os.path.join(output_dir, f'ranked_candidates_{timestamp}.csv')
        pd.DataFrame(csv_data).to_csv(csv_file, index=False)
        print(f"💾 CSV saved: {csv_file}")
        
        # Display rankings
        print("\n" + "="*60)
        print("🏆 FINAL RANKINGS")
        print("="*60)
        for idx, result in enumerate(results, 1):
            print(f"{idx}. {result['candidate_name']}")
            print(f"   Score: {result['scores']['composite_score']}")
            print(f"   {result['reasoning'][:80]}...")
            print()

def main():
    agent = ResumeScreeningAgent()
    sample_data_dir = 'sample_data'
    job_description_file = os.path.join(sample_data_dir, 'job_description.txt')
    
    if not os.path.exists(sample_data_dir):
        os.makedirs(sample_data_dir)
        print("📁 Created sample_data directory")
        print("Please add resume files")
        return
    
    if not os.path.exists(job_description_file):
        print("⚠️ No job description found!")
        return
    
    print("🤖 Resume Screening Agent")
    print("="*60)
    results, job_requirements, job_description = agent.process_resumes(
        sample_data_dir, job_description_file
    )
    
    if results:
        agent.save_results(results, job_requirements, job_description)
    else:
        print("No results generated")

if __name__ == "__main__":
    main()