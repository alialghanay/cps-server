from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from file.models import File
from analysis.models import Feedback
from analysis.serializers import FeedbackSerializer

class FeedbackViewSet(viewsets.ModelViewSet):
    """
    API endpoint for patients to submit feedback on their reports.
    """
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        Patients can only view their own feedback.
        """
        return Feedback.objects.filter(patient=self.request.user)

    def perform_create(self, serializer):
        """
        Enforces feedback submission rules:
        - Only patients can submit feedback.
        - Patients can only submit feedback for their own reports.
        - Patients can only submit feedback for files with status `ready_download`.
        """
        user = self.request.user
        file_id = self.request.data.get("file")

        if not file_id:
            raise PermissionDenied("A file ID is required to submit feedback.")

        try:
            file_obj = File.objects.get(id=file_id, patient=user)
        except File.DoesNotExist:
            raise PermissionDenied("You can only provide feedback on your own reports.")

        if file_obj.status != "ready_download":
            return Response(
                {"detail": "You can only provide feedback on downloaded reports."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer.save(patient=user, file=file_obj)