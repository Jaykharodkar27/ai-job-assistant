from rest_framework import serializers
from .models import MatchAnalysis

class MatchAnalysisSerializer(serializers.ModelSerializer):         #Automatically converts MatchAnalysis database rows to JSON (for output) and validates incoming JSON (for input). 
    class Meta:                                                     #Inner configuration class telling DRF which model to look at.
        model = MatchAnalysis
        fields = ['id', 'job_description', 'resume_text', 'ai_feedback', 'created_at']          #The exact JSON keys sent to/from the frontend.
        read_only_fields =['id', 'ai_feedback', 'created_at']                                   #Tells DRF that the user shouldn't send id, ai_feedback, or created_at—our backend and AI will fill those in.
    