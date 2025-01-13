class FileReportView(viewsets.ReadOnlyModelViewSet):
    """
    View to list all files that have a Diagnosis with is_approved=True.
    Accessible to all authenticated users.
    """
    queryset = File.objects.filter(diagnosis__is_approved=True)
    serializer_class = FileSerializer
    permission_classes = [IsAuthenticated, IsEmployeeRole]

    allowed_roles = ['data_entry', 'reception', 'specialist', 'consultant']
    
    def get_queryset(self):
        """Override the queryset to only return files with a diagnosis that is approved."""
        return self.queryset



class FileDiagnosisView(viewsets.ModelViewSet):
    """
    View to list files but only allow updating Diagnosis data.
    If Diagnosis is approved, only admins can modify the 'is_approved' field.
    """
    queryset = File.objects.all()
    serializer_class = FileSerializer
    permission_classes = [IsAuthenticated, IsEmployeeRole | IsDoctor]

    def get_queryset(self):
        """Return all files but filter out files without Diagnosis."""
        return self.queryset.exclude(diagnosis__isnull=True)

    def update(self, request, *args, **kwargs):
        """Allow updating Diagnosis fields, with restrictions on 'is_approved'."""
        file = self.get_object()
        diagnosis_data = request.data.get("diagnosis", {})
        diagnosis = file.diagnosis

        if diagnosis and 'is_approved' in diagnosis_data:
            # If the Diagnosis is approved, only admins can change 'is_approved'
            if diagnosis.is_approved and not request.user.is_staff:
                raise PermissionDenied("Only admins can change 'is_approved' once it is approved.")
        
        # Continue with updating the file
        return super().update(request, *args, **kwargs)

    def perform_update(self, serializer):
        """Override perform_update to ensure 'updated_by' is always set."""
        request = self.context.get('request')
        file = serializer.instance
        file.updated_by = request.user
        file.save()
        return super().perform_update(serializer)