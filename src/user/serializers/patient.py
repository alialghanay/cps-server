from rest_framework import serializers
from user.models import Patient
from management.models import City, National
from common.adapter import camel_to_snake, snake_to_camel
import random
import string
import logging
logger = logging.getLogger(__name__)

class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model."""
    name = serializers.SerializerMethodField()
    id_or_passport = serializers.CharField(required=False, allow_null=True, allow_blank=True)  # ✅ Optional
    password = serializers.CharField(write_only=True, required=False)
    nationality = serializers.PrimaryKeyRelatedField(queryset=National.objects.all())
    city = serializers.PrimaryKeyRelatedField(queryset=City.objects.all())
    residence = serializers.PrimaryKeyRelatedField(queryset=City.objects.all())
    national_id = serializers.CharField(write_only=True, required=False)
    passport_number = serializers.CharField(write_only=True, required=False)
    first_name = serializers.CharField(write_only=True, required=True)
    last_name = serializers.CharField(write_only=True, required=True)
    middle_name = serializers.CharField(write_only=True, required=False, allow_blank=True, allow_null=True)
    username = serializers.CharField(write_only=True, required=False)
    phone_number = serializers.CharField(required=True)  # ✅ Now required
    class Meta:
        model = Patient
        fields = "__all__"

    def get_name(self, obj):
        """Concatenate first_name, middle_name, and last_name to create full_name."""
        return f"{obj.first_name} {obj.middle_name} {obj.last_name}".strip()
    
    def validate_id_or_passport(self, value):
        """Ensure that id_or_passport is optional but follows proper format."""
        if value and len(value) < 5:
            raise serializers.ValidationError("ID or Passport number is too short.")
        return value

    def validate(self, data):
        """Ensure either national_id or passport_number is provided and valid."""
        instance = getattr(self, "instance", None)
        phone_number = data.get("phone_number", getattr(instance, "phone_number", None))
        id_or_passport = data.get("id_or_passport", getattr(instance, "id_or_passport", None))
        nationality = data.get("nationality", getattr(instance, "nationality", None))
        middle_name = data.get("middle_name", getattr(instance, "middle_name", None))
        
        
      # Remove middle_name if blank or None
        if not middle_name:
            data.pop("middle_name", None)
            


       # Phone number is required
        if not phone_number:
            raise serializers.ValidationError("Phone number is required.")

        # If nationality is Libyan, id_or_passport should be valid if provided
        if nationality.name == "ليبي" and id_or_passport and len(id_or_passport) != 11:
            raise serializers.ValidationError("A valid National ID (11 digits) is required for Libyans.")

        return data

    def validate_username(self, username):
        """Ensure that the username is unique only if it has changed."""
        instance = getattr(self, "instance", None)
        if instance and instance.username == username:
            # Skip validation if the username has not changed
            return username

        if Patient.objects.filter(username=username).exists():
            raise serializers.ValidationError("Username must be unique.")

        return username
        
    def create(self, validated_data):
        """Automatically set username and system-generated password."""
        phone_number = validated_data.get("phone_number")
        username = phone_number

        # Determine username

        # Validate username uniqueness
        self.validate_username(username)

        # Generate a random password if not provided
        password = validated_data.pop("password", self.generate_password())

        # Set username and password
        validated_data["username"] = username

        # Save Patient instance
        patient = super().create(validated_data)
        patient.set_password(password)  # Hash the generated password
        patient.save()

        # Store the generated password in the context for later use in `to_representation`
        self.context["password"] = password
        return patient

    def update(self, instance, validated_data):
        """Update the Patient instance without forcing phone number validation if unchanged."""
        phone_number = validated_data.get("phone_number", instance.phone_number)
        username = validated_data.get("username", instance.username)

        logger.info(f"Updating Patient: {instance.id}, Phone Number: {phone_number}")

        username = phone_number
       
        # Validate username uniqueness
        self.validate_username(username)

         # Check if the username is changing
        if instance.username != username:
            instance.username = username

        # ✅ Update other fields in the instance
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        logger.info(f"Updated instance: {instance}")
        instance.save()
        return instance

    @staticmethod
    def generate_password(length=12):
        """Generate a random password."""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

    def to_representation(self, instance):
        data = super().to_representation(instance)

        # Attach the generated password in POST responses
        request = self.context.get("request")
        if request and request.method == "POST" and "password" in self.context:
            data["password"] = self.context["password"]

        # Convert to camelCase
        return {snake_to_camel(k): v for k, v in data.items()}

    def to_internal_value(self, data):
        # Convert camelCase to snake_case
        data = {camel_to_snake(k): v for k, v in data.items()}
       # Check if `nationality` is already a model instance
        if isinstance(data.get("nationality"), National):
            data["nationality"] = data["nationality"].id  # Use its ID
        elif isinstance(data.get("nationality"), dict):
            data["nationality"] = data["nationality"].get("id")  # Extract ID from the dict

        # Similarly handle `city` and `residence`
        if isinstance(data.get("city"), City):
            data["city"] = data["city"].id
        elif isinstance(data.get("city"), dict):
            data["city"] = data["city"].get("id")

        if isinstance(data.get("residence"), City):
            data["residence"] = data["residence"].id
        elif isinstance(data.get("residence"), dict):
            data["residence"] = data["residence"].get("id")

        return super().to_internal_value(data)