from rest_framework.pagination import PageNumberPagination
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from django.template.loader import render_to_string
from weasyprint import HTML
from django.http import HttpResponse
from file.models import File
from file.serializers import FileSerializer
from django.templatetags.static import static

class ReportViewSet(viewsets.ViewSet):
    """
    ViewSet for generating reports for files.
    - For roles ["Reception", "DataEntry", "Specialist", "Consultant", "Admin"], provide `ready_download` files.
    - For `Patient` users, provide only their files with current status if not `ready_download`.
    """

    permission_classes = [IsAuthenticated]

    def get_queryset(self, request):
        """
        Get files based on user role and permissions.
        """
        user = request.user
        user_role = getattr(request, "user_role", None)

        if user_role in ["Reception", "DataEntry", "Specialist", "Consultant", "Admin"]:
            return File.objects.filter(status="ready_download").order_by("-created_at")
        elif user_role == "Patient":
            return File.objects.filter(patient=user).order_by("-created_at")
        else:
            return File.objects.none()

    def list(self, request):
        """
        List files for the current user based on their role and permissions, with pagination.
        """
        queryset = self.get_queryset(request)

        # Apply pagination manually
        paginator = PageNumberPagination()
        paginator.page_size = 5  # You can adjust the page size as needed
        paginated_queryset = paginator.paginate_queryset(queryset, request)

        # Serialize the paginated data
        serializer = FileSerializer(paginated_queryset, many=True)

        # Return paginated response
        return paginator.get_paginated_response(serializer.data)

    @action(detail=True, methods=["get"], url_path="generate-pdf")
    def generate_pdf(self, request, pk=None):
        """
        Generate a PDF report for a specific file if it has `ready_download` status.
        """
        try:
            file_obj = File.objects.get(pk=pk)
        except File.DoesNotExist:
            return Response({"detail": "File not found."}, status=status.HTTP_404_NOT_FOUND)

        # Role and status validation
        user = request.user
        user_role = getattr(request, "user_role", None)

        if user_role in ["Reception", "DataEntry", "Specialist", "Consultant", "Admin"]:
            if file_obj.status != "ready_download":
                return Response({"detail": f"File is not ready for download. Current status: {file_obj.status}"},
                                status=status.HTTP_400_BAD_REQUEST)
        elif user_role == "Patient":
            if file_obj.patient.id != user.id:
                return Response({"detail": "You do not have access to this file."}, status=status.HTTP_403_FORBIDDEN)
            if file_obj.status != "ready_download":
                return Response({"status": file_obj.status}, status=status.HTTP_200_OK)
        else:
            return Response({"detail": "You do not have permission to access this file."},
                            status=status.HTTP_403_FORBIDDEN)
        
        # Set up absolute URL for static files
        static_url = request.build_absolute_uri(static(""))
        print(static_url)
        # Render the PDF
        context = {
            "file": file_obj,
            "patient": file_obj.patient,
            "clinic_data": file_obj.clinic_data,
            "diagnosis": file_obj.diagnosis,
            "samples": file_obj.sample.all(),
            "static_url": static_url,
        }

        html_content = render_to_string("report.html", context)
        pdf = HTML(string=html_content, base_url=static_url).write_pdf()

        # Serve the PDF as a response
        response = HttpResponse(pdf, content_type="application/pdf")
        response["Content-Disposition"] = f'inline; filename="file_report_{file_obj.file_no}.pdf"'
        return response
    
   
    @action(detail=False, methods=["get"], url_path="patient-report")
    def get_patient_report(self, request):
        """
        Retrieve the single report for the Patient user.
        - Only fetch the most recent file belonging to the patient.
        """
        user = request.user
        user_role = getattr(request, "user_role", None)

        if user_role != "Patient":
            return Response(
                {"detail": "You do not have permission to access patient-specific reports."},
                status=status.HTTP_403_FORBIDDEN,
            )

        # Fetch the most recent file for the patient
        file_obj = File.objects.filter(patient=user).order_by("-created_at").first()

        if not file_obj:
            return Response({"detail": "No reports available."}, status=status.HTTP_404_NOT_FOUND)

        # Serialize the file data
        serializer = FileSerializer(file_obj)

        return Response(serializer.data, status=status.HTTP_200_OK)