from rest_framework import serializers
from file.models import Sample
from management.models import SubOrgan, Cytology
from django.contrib.contenttypes.models import ContentType
from common.adapter import camel_to_snake, snake_to_camel

class SampleSerializer(serializers.ModelSerializer):
    """Serializer for Sample model"""

    sample_source = serializers.PrimaryKeyRelatedField(queryset=SubOrgan.objects.none(), required=True)

    def __init__(self, *args, **kwargs):
        """Initialize the serializer and dynamically set the queryset for sample_source."""
        super().__init__(*args, **kwargs)
        # Default queryset for `sample_source` is all SubOrgan objects
        self.fields["sample_source"].queryset = SubOrgan.objects.all()

    def validate(self, data):
        """Validate sample_source based on sample_type."""
        sample_type = data.get("sample_type")
        sample_source = data.get("sample_source")

        if sample_type == "cytology":
            # If the sample type is `cytology`, validate against Cytology
            if not Cytology.objects.filter(id=sample_source.id).exists():
                raise serializers.ValidationError(
                    {"sample_source": "Cytology samples must be related to a Cytology object."}
                )
        else:
            # For all other sample types (default: suborgan), validate against SubOrgan
            if not SubOrgan.objects.filter(id=sample_source.id).exists():
                raise serializers.ValidationError(
                    {"sample_source": "SubOrgan samples must be related to a SubOrgan object."}
                )
        return data

    def save_generic_fk_fields(self, validated_data):
        """Set content_type and object_id for the GenericForeignKey."""
        sample_source = validated_data.pop("sample_source", None)  # Gracefully handle missing sample_source
        if sample_source is None:
            return  # If sample_source is not present, don't modify it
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

    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)

    class Meta:
        model = Sample
        exclude = ["content_type", "object_id"]  # Exclude GenericForeignKey fields from direct validation