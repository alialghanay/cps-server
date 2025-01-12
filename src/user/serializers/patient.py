import random
import string
from rest_framework import serializers
from user.models import Patient
from management.models import City, National
from core.adapter import camel_to_snake, snake_to_camel

class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model."""
    name = serializers.SerializerMethodField()
    id_or_passport = serializers.SerializerMethodField()
    password = serializers.CharField(write_only=True, required=False)
    generated_password = serializers.SerializerMethodField(read_only=True)
    nationality = serializers.PrimaryKeyRelatedField(queryset=National.objects.all())
    city = serializers.PrimaryKeyRelatedField(queryset=City.objects.all())
    residence = serializers.PrimaryKeyRelatedField(queryset=City.objects.all())

    class Meta:
        model = Patient
        fields = [
            "id",
            "last_login",
            "is_superuser",
            "username",
            "name",
            "first_name",
            "middle_name",
            "last_name",
            "full_name_in_arabic",
            "mother_name",
            "gerder",
            "birth_date",
            "nationality",
            "id_or_passport", 
            "national_id",
            "passport_number",
            "city",
            "residence",
            "address",
            "email",
            "phone_number",
            "is_active",
            "date_joined",
            "password",  # This is included only for POST requests
            "generated_password",  # This is included only for POST responses
        ]
        
        extra_kwargs = {
            "username": {"read_only": True},
            "password": {"write_only": True}, # Only used for creating new patients
            "national_id": {"write_only": True}, # Only used for creating new patients
            "passport_number": {"write_only": True}, # Only used for creating new patients
            "first_name": {"write_only": True},
            "middle_name": {"write_only": True},
            "last_name": {"write_only": True},
        }

    def get_name(self, obj):
        """Concatenate first_name, middle_name, and last_name to create full_name."""
        return f"{obj.first_name} {obj.middle_name} {obj.last_name}".strip()

    def get_id_or_passport(self, obj):
        """
        Show national_id for Libyans, and passport_number for non-Libyans.
        """
        if obj.nationality.name == "ليبي" and obj.national_id:
            return {"type": "National ID", "value": obj.national_id}
        elif obj.passport_number:
            return {"type": "Passport Number", "value": obj.passport_number}
        return None

    def validate(self, data):
        """
        Ensure either national_id or passport_number is provided and valid.
        """
        instance = getattr(self, "instance", None)
        national_id = data.get("national_id", getattr(instance, "national_id", None))
        passport_number = data.get("passport_number", getattr(instance, "passport_number", None))
        nationality = data.get("nationality", getattr(instance, "nationality", None))
        
        if nationality.name == "ليبي" and not national_id:
            raise serializers.ValidationError(
                {"national_id": "Libyan nationality requires a National ID."}
            )
        if nationality.name != "ليبي" and not passport_number:
            raise serializers.ValidationError(
                {"passport_number": "Non-Libyan nationality requires a Passport Number."}
            )
        return data

    def create(self, validated_data):
        """
        Automatically set username and system-generated password.
        """
        national_id = validated_data.get("national_id")
        passport_number = validated_data.get("passport_number")

        # Determine id_or_passport value
        if national_id:
            username = national_id
        elif passport_number:
            username = passport_number
        else:
            raise serializers.ValidationError(
                {"detail": "Either national_id or passport_number must be provided."}
            )

        # Generate a random password
        password = self.generate_password()

        # Set username and password
        validated_data["username"] = username
        validated_data["password"] = password

        # Save Patient instance
        patient = super().create(validated_data)
        patient.set_password(password)  # Hash the generated password
        patient.save()

        # Attach password for the response
        self._generated_password = password
        return patient

    def update(self, instance, validated_data):
        """
        Update the Patient instance.
        """
        national_id = validated_data.get("national_id", instance.national_id)
        passport_number = validated_data.get("passport_number", instance.passport_number)

        # Determine id_or_passport value
        if national_id:
            username = national_id
        elif passport_number:
            username = passport_number
        else:
            raise serializers.ValidationError(
                {"detail": "Either national_id or passport_number must be provided."}
            )

        # Check if the username is changing
        if instance.username != username:
            # Ensure the new username is unique
            if Patient.objects.filter(username=username).exists():
                raise serializers.ValidationError(
                    {"username": "A patient with this username already exists."}
                )

        # Update the instance with the new data
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.username = username
        instance.save()
        return instance

    def get_generated_password(self, obj):
        # Return the generated password if it exists
        return getattr(self, '_generated_password', None)

    def to_representation(self, instance):
        data = super().to_representation(instance)

        # Ensure 'password' is not included in the patient nested representation
        if "patient" in data and "password" in data["patient"]:
            data["patient"].pop("password")
        
        # Convert to camelCase
        return {snake_to_camel(k): v for k, v in data.items()}

    @staticmethod
    def generate_password(length=12):
        """Generate a random alphanumeric password."""
        chars = string.ascii_letters + string.digits + string.punctuation
        return ''.join(random.choices(chars, k=length))

    # Convert field names from snake_case to camelCase when sending data to the frontend
    def to_representation(self, instance):
        data = super().to_representation(instance)
        return {snake_to_camel(k): v for k, v in data.items()}

    # Convert field names from camelCase to snake_case when accepting data from the frontend
    def to_internal_value(self, data):
        data = {camel_to_snake(k): v for k, v in data.items()}
        return super().to_internal_value(data)