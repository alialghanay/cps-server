from rest_framework import serializers
from django.db import transaction
from django.contrib.contenttypes.models import ContentType
from file.models import Diagnosis, File
from user.models import User
from common.adapter import camel_to_snake, snake_to_camel

class DiagnosisSerializer(serializers.ModelSerializer):
    """
    Updated DiagnosisSerializer:
    - `file` (int) is a write-only field letting the client specify which File to attach this Diagnosis to.
    - In `create()`, we link the new Diagnosis to that File and update the File's status if needed.
    """

    # The client must send a `file` ID to link the new Diagnosis to a File
    file = serializers.IntegerField(write_only=True, required=True)

    class Meta:
        model = Diagnosis
        # If you only want to exclude nothing except the "file" pseudo-field, do:
        fields = [
            "id", 
            "macroscopic", 
            "microscopic",
            "reserve",
            "timestamp",
            "is_approved",
            "diagnosis",
            "toummor_type",
            "file",  # "file" is not an actual model field, but included in serializer
        ]
        read_only_fields = ["id", "timestamp", "is_approved"]  

    def to_representation(self, instance):
        """
        Convert the model fields from snake_case to camelCase for the response.
        """
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """
        Convert incoming camelCase keys to snake_case before validation.
        """
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

    @transaction.atomic
    def create(self, validated_data):
        """
        Create a new Diagnosis record and attach it to the given File.
        Also optionally enforce role/status checks to ensure the user can do this.
        """
        request = self.context.get("request")
        user = request.user

        # 1) Pop out the file ID from the incoming data
        file_id = validated_data.pop("file")

        # 2) Retrieve the specified File
        try:
            file_obj = File.objects.select_for_update().get(pk=file_id)
        except File.DoesNotExist:
            raise serializers.ValidationError({"file": f"File with id={file_id} does not exist."})

        # ---------------------------
        # OPTIONAL: Enforce role checks:
        # Suppose we only allow these roles to create a Diagnosis:
        allowed_roles = ["sho", "data_entry", "specialist", "consultant", "admin"]
        if user.role not in allowed_roles:
            raise serializers.ValidationError({"detail": "You do not have permission to create a diagnosis."})

        # OPTIONAL: Enforce File status check
        # For example, only if status in ['assigned', 'in_progress'] can a new diagnosis be created
        if file_obj.status not in ["assigned", "in_progress", "pending"]:
            raise serializers.ValidationError({"detail": f"Cannot add diagnosis. File status is {file_obj.status}."})
        # ---------------------------

        # 3) Actually create the Diagnosis row
        diagnosis = super().create(validated_data)

        # 4) Attach the new Diagnosis to the File
        file_obj.diagnosis = diagnosis

        # 5) Optionally update the File's status
        # If you want the presence of a new diagnosis to put the file into "waiting_approval", do so:
        # e.g. file_obj.status = "waiting_approval"

        file_obj.save()

        return diagnosis