from rest_framework import serializers
from file.models import Sample
from management.models import SubOrgan, Cytology
from django.contrib.contenttypes.models import ContentType
from common.adapter import camel_to_snake, snake_to_camel
from django.db.models import Model  # Import the correct base class

class SampleSerializer(serializers.ModelSerializer):
    """Serializer for Sample model"""

    sample_source = serializers.PrimaryKeyRelatedField(queryset=SubOrgan.objects.none(), required=True)

    def __init__(self, *args, **kwargs):
        """Initialize the serializer and dynamically set the queryset for sample_source."""
        super().__init__(*args, **kwargs)
        self.fields["sample_source"].queryset = SubOrgan.objects.all()  # Default queryset is all SubOrgan objects

    def validate(self, data):
        """Validate sample_source based on sample_type."""
        sample_type = data.get("sample_type")
        sample_source = data.get("sample_source")

        if sample_type == "cytology":
            # Validate against Cytology for `cytology` sample type
            if not Cytology.objects.filter(id=sample_source.id).exists():
                raise serializers.ValidationError(
                    {"sample_source": "Cytology samples must be related to a Cytology object."}
                )
        else:
            # Default to SubOrgan validation
            if not SubOrgan.objects.filter(id=sample_source.id).exists():
                raise serializers.ValidationError(
                    {"sample_source": "SubOrgan samples must be related to a SubOrgan object."}
                )
        return data

    def save_generic_fk_fields(self, validated_data):
        """Set content_type and object_id for the GenericForeignKey."""
        sample_source = validated_data.pop("sample_source", None)
        if sample_source is None:
            return  # Gracefully handle missing sample_source
        sample_type = validated_data.get("sample_type")

        if sample_type == "cytology":
            validated_data["content_type"] = ContentType.objects.get_for_model(Cytology)
            validated_data["object_id"] = sample_source.id
        else:
            validated_data["content_type"] = ContentType.objects.get_for_model(SubOrgan)
            validated_data["object_id"] = sample_source.id

    def create(self, validated_data):
        """Handle creation by setting GenericForeignKey fields."""
        self.save_generic_fk_fields(validated_data)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        """Handle updates by setting GenericForeignKey fields."""
        self.save_generic_fk_fields(validated_data)
        return super().update(instance, validated_data)

    def to_representation(self, instance):
        """Convert field names from snake_case to camelCase for the frontend."""
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        """
        Convert camelCase keys from input data to snake_case for backend compatibility.
        Convert related model instances to their primary key values.
        """
        data = {camel_to_snake(k): v for k, v in data.items()}

        # Convert sample_source instance to its ID if necessary
        if isinstance(data.get("sample_source"), Model):
            data["sample_source"] = data["sample_source"].id

        return super().to_internal_value(data)

    class Meta:
        model = Sample
        exclude = ["content_type", "object_id"]  # Exclude GenericForeignKey fields from direct validation