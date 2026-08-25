# Resume Screening Agent

An AI-powered resume screening system that ranks candidates against job descriptions using NLP and machine learning.

## 🎯 Overview

This agent automates resume screening by:
- Parsing multiple resume formats (PDF, DOCX, TXT)
- Extracting skills, experience, and education
- Computing relevance scores using TF-IDF and cosine similarity
- Generating ranked results with detailed reasoning

## ⚡ Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key (optional for advanced features)

### Installation

```bash
# Clone or download the repository
cd resume-screening-agent

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Generate sample data
python utils.py

# Run the agent
python main.py