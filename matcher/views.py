from django.shortcuts import render
import os
from google import genai
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MatchAnalysis
from .serializers import MatchAnalysisSerializer

@api_view(['POST', 'GET'])
def analyze_match(request):
    if request.method == 'Get':
        analyses = MatchAnalysis.objects.all().order_by('-created_at')      #.order_by('-created_at'): Fetches all saved records, newest first (- means descending).
        serializer =MatchAnalysisSerializer(analyses, many=True)            #Tells the serializer it is converting a list of database objects, not just one.
        return Response(serializer.data)

    serializer = MatchAnalysisSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    job_desc =serializer.validated_data['job_description']  
    resume = serializer.validated_data['resume_text']

    prompt = f"""
    Compare this resume against the job description.
    Return:
    1. Match score out of 100
    2. 3 key strengths
    3. 3 missing skills or areas to imporove
    
    Job Description:
    {job_desc}
    
    Resume:
    {resume}
    """

    client =genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    ai_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    instance = serializer.save(ai_feedback=ai_response.text)            #Inserts the new row into the database plus the AI's response text.
    return Response(MatchAnalysisSerializer(instance).data, status=status.HTTP_201_CREATED)     #Returns the completed JSON object along with HTTP status 201 (meaning "Created successfully").
