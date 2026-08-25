# utils.py - Sample Data Generator
def create_sample_data():
    """Create sample job description and resumes for testing"""
    import os
    
    # Create sample_data directory
    os.makedirs('sample_data', exist_ok=True)
    
    # Job Description
    jd_content = """
    JOB DESCRIPTION: Senior AI Engineer
    
    We are looking for an experienced AI Engineer to join our team.
    
    Requirements:
    - 5+ years of experience in software development
    - 3+ years in AI/ML development
    - Strong proficiency in Python
    - Experience with machine learning frameworks (TensorFlow, PyTorch)
    - Knowledge of NLP and computer vision
    - Experience with cloud platforms (AWS, GCP, or Azure)
    - Strong SQL and data analysis skills
    - Experience with deployment and MLOps
    
    Responsibilities:
    - Design and implement AI solutions
    - Work with cross-functional teams
    - Mentor junior engineers
    
    Nice to have:
    - Experience with LLMs and RAG systems
    - Experience with Docker and Kubernetes
    """
    
    with open('sample_data/job_description.txt', 'w') as f:
        f.write(jd_content)
    
    # Resume 1 - Strong Candidate
    resume1 = """
    JOHN DOE - Senior ML Engineer
    
    Experience:
    - 7 years in AI/ML development
    - Senior ML Engineer at TechCorp (2020-2024)
    - ML Engineer at DataSoft (2017-2020)
    
    Skills: Python, TensorFlow, PyTorch, SQL, AWS, Docker, Kubernetes, NLP
    
    Education:
    - M.S. in Computer Science, Stanford University
    - B.S. in Computer Science, UC Berkeley
    
    Projects:
    - Developed production RAG system with 95% accuracy
    - Built computer vision pipeline for autonomous vehicles
    """
    
    # Resume 2 - Medium Candidate
    resume2 = """
    JANE SMITH - Data Scientist
    
    Experience:
    - 4 years in data science
    - Data Scientist at DataCorp (2021-2024)
    - Junior Data Scientist at AnalyticsPro (2020-2021)
    
    Skills: Python, R, SQL, Tableau, Machine Learning, Statistics
    
    Education:
    - M.S. in Data Science, Columbia University
    - B.S. in Mathematics, University of Toronto
    
    Projects:
    - Customer segmentation using ML
    - A/B testing platform development
    """
    
    # Resume 3 - Weak Candidate
    resume3 = """
    BOB JOHNSON - Software Developer
    
    Experience:
    - 2 years in software development
    - Full Stack Developer at WebTech (2022-2024)
    
    Skills: JavaScript, React, Node.js, MongoDB, CSS
    
    Education:
    - B.S. in Computer Science, University of Texas
    
    Projects:
    - E-commerce website development
    - Mobile app for inventory management
    """
    
    # Write files
    with open('sample_data/resume1.txt', 'w') as f:
        f.write(resume1)
    with open('sample_data/resume2.txt', 'w') as f:
        f.write(resume2)
    with open('sample_data/resume3.txt', 'w') as f:
        f.write(resume3)
    
    print("✅ Sample data created in sample_data/")
    print("   - job_description.txt")
    print("   - resume1.txt (Strong candidate)")
    print("   - resume2.txt (Medium candidate)")
    print("   - resume3.txt (Weak candidate)")

if __name__ == "__main__":
    create_sample_data()