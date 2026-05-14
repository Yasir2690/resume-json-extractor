\# 🤖 AI Resume JSON Extractor



A web application that extracts structured information from resumes and returns it as JSON.



\## Features



\- Extracts \*\*Name\*\*, \*\*Years of Experience\*\*, \*\*Skills\*\*, \*\*Education\*\*, and \*\*Role\*\*

\- Clean JSON output

\- Simple web interface built with Gradio



\## Installation



```bash

pip install -r requirements.txt

Usage
python app.py
Example
Input Resume:

text
John Williams
Senior Python Developer
7 years of experience
Skills: Python, Django, React, AWS
Education: Master's in CS, Stanford
Output JSON:

json
{
  "name": "John Williams",
  "years_experience": 7,
  "skills": ["Python", "Django", "React", "AWS"],
  "education": "Master's in CS, Stanford",
  "role": "Senior Python Developer"
}
Technologies
Python

Gradio (Web Interface)

