import gradio as gr
import json
import re

def extract_resume_data(resume_text):
    """Extract structured data from resume text"""
    
    result = {
        "name": "",
        "years_experience": 0,
        "skills": [],
        "education": "",
        "role": ""
    }
    
    # Extract name (first line)
    lines = resume_text.strip().split('\n')
    if lines and len(lines[0]) < 60:
        result["name"] = lines[0].strip()
    
    # Extract years of experience
    year_match = re.search(r'(\d+)\s*(?:years|yrs?)', resume_text.lower())
    if year_match:
        result["years_experience"] = int(year_match.group(1))
    
    # Extract skills
    skill_keywords = ['Python', 'Java', 'JavaScript', 'React', 'Vue', 'Angular', 
                      'SQL', 'AWS', 'Docker', 'Kubernetes', 'TensorFlow', 'PyTorch',
                      'Django', 'Flask', 'Spring', 'Node.js', 'TypeScript']
    for skill in skill_keywords:
        if skill.lower() in resume_text.lower():
            result["skills"].append(skill)
    
    # Extract education
    edu_match = re.search(r'(PhD|Master|Bachelor|BS|MS|BSc|MSc)\s+in\s+[^,.]+', resume_text, re.I)
    if edu_match:
        result["education"] = edu_match.group()
    
    # Extract role
    role_match = re.search(r'(Senior|Lead|Principal|Junior)?\s*(Engineer|Developer|Scientist|Analyst|Architect|Manager)', resume_text, re.I)
    if role_match:
        result["role"] = role_match.group()
    
    return result

# Create Gradio interface
iface = gr.Interface(
    fn=extract_resume_data,
    inputs=gr.Textbox(lines=15, placeholder="Paste resume here...", label="📄 Resume Text"),
    outputs=gr.JSON(label="📊 Extracted Data"),
    title="🤖 AI Resume JSON Extractor",
    description="Extracts name, years of experience, skills, education, and role from any resume."
)

iface.launch(share=True)