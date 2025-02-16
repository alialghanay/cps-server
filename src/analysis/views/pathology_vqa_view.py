# stil working on this View i don't think it's will be ready in time
from rest_framework.views import APIView
from rest_framework.response import Response
from transformers import AutoTokenizer, AutoProcessor, AutoModelForVision2Seq
from PIL import Image
import io

class PathologyVQAView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Load model and processor
        self.model_name = "Salesforce/blip-vqa-base"
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.processor = AutoProcessor.from_pretrained(self.model_name, is_vqa=True)
        self.model = AutoModelForVision2Seq.from_pretrained(self.model_name)

    def post(self, request):
        try:
            # Get image and question from the request
            image_file = request.FILES.get("image")
            question = request.data.get("question")

            if not image_file or not question:
                return Response({"error": "Image and question are required."}, status=400)

            # Load the image
            image = Image.open(io.BytesIO(image_file.read())).convert("RGB")

            # Process the inputs
            inputs = self.processor(images=image, text=question, return_tensors="pt")

            # Perform inference
            outputs = self.model.generate(**inputs)

            # Decode the answer
            answer = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

            return Response({"question": question, "answer": answer})
        except Exception as e:
            return Response({"error": "Failed to process the request.", "details": str(e)}, status=500)