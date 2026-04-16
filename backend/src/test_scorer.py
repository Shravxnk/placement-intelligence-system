from scorer import calculate_company_fit

resume = """
Built machine learning models for fraud detection.
Worked on NLP resume ranking system.
Led technical college events.
"""

jd = """
Looking for AI intern with machine learning, NLP,
Python, and leadership skills.
"""

score = calculate_company_fit(resume, jd)

print(f"🎯 Company Fit Score: {score}%")