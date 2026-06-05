from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

def fake_ai_analysis(text):
    return {
        "score": 72,
        "missing_skills": ["Docker", "AWS"],
        "suggestions": "Improve project descriptions and add metrics."
    }
