from django.db import models

# Create your models here.

class MatchAnalysis(models.Model):      
    job_description = models.TextField()
    resume_text = models.TextField()
    ai_feedback = models.TextField(blank=True)      #blank=true means field can be empty before ai generates answer
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis #{self.id} - {self.created_at.strftime('%Y-%m-%d')}"
    