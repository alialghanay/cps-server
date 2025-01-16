import os
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from rest_framework import status
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class SpeechRecognitionView(APIView):
    parser_classes = [MultiPartParser]  # Allow file uploads

    def post(self, request):
        # Get the Hugging Face API token from the environment
        hf_token = os.getenv("HF_API_TOKEN")
        if not hf_token:
            return Response(
                {"error": "Hugging Face API token not found in environment variables."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        API_URL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3-turbo"
        headers = {"Authorization": f"Bearer {hf_token}"}

        # Check if a file is provided
        file = request.FILES.get("file")
        if not file:
            return Response(
                {"error": "No file provided. Please upload an audio file."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Read the uploaded file
        file_data = file.read()

        try:
            # Send the audio file to the Hugging Face API
            response = requests.post(API_URL, headers=headers, data=file_data)

            # Check if the API call was successful
            if response.status_code == 200:
                return Response(response.json(), status=status.HTTP_200_OK)
            else:
                return Response(
                    {
                        "error": "Failed to process the audio file.",
                        "details": response.json(),
                    },
                    status=response.status_code,
                )

        except Exception as e:
            return Response(
                {"error": "An error occurred while processing the request.", "details": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )