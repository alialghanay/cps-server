from rest_framework import viewsets, mixins, status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from file.models import Sample
from file.serializers import SampleSerializer


class SampleViewSet(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):
    """
    A minimal ViewSet to let users:
      - retrieve the existing sample (GET /samples/<id>/)
      - update the sample's `image` field (PATCH/PUT /samples/<id>/)

    We intentionally:
      - disallow creating brand-new samples from here (the File endpoint does that).
      - disallow listing all samples (unless you want it).
      - disallow destroying samples.

    If you want listing or partial listing, you can add `mixins.ListModelMixin`.
    """

    queryset = Sample.objects.all()
    serializer_class = SampleSerializer
    permission_classes = [IsAuthenticated]

    allowed_roles = ["specialist", "consultant", "sho", "admin"]

    # We only let GET, PUT, PATCH requests through:
    http_method_names = ["get", "put", "patch"]

    def update(self, request, *args, **kwargs):
        """
        In this method, we can further restrict *which fields* can be updated.
        For example, we might only allow the `image` field to change.
        If the user tries to update any other fields, we reject it.
        """
        # We retrieve the existing object
        instance = self.get_object()

        # We'll convert the request data to the internal format:
        data = request.data.copy()

        # Option 1: if you want to allow *only* `image`, forcibly remove everything else:
        allowed_fields = {"image"}
        for field_name in list(data.keys()):
            if field_name not in allowed_fields:
                data.pop(field_name)

        # Then do the normal update flow
        serializer = self.get_serializer(instance, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)