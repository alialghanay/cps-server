from rest_framework import serializers
from user.models import Patient

class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient model."""
    
    name = serializers.SerializerMethodField()

    id_or_passport = serializers.SerializerMethodField()

    class Meta:
        model = Patient
        fields = [
            "id",
            "last_login",
            "is_superuser",
            "username",
            "name",
            "full_name_in_arabic",
            "mother_name",
            "gerder",
            "birth_date",
            "nationality",
            "id_or_passport",  
            "city",
            "residence",
            "address",
            "email",
            "phone_number",
            "is_active",
            "date_joined",
        ]
        
        extra_kwargs = {
            "username": {"read_only": True},  # Prevent setting manually
            "password": {"write_only": True},  # Optional for manual password
        }

    def get_name(self, obj):
        """Concatenate first_name, middle_name, and last_name to create full_name."""
        return f"{obj.first_name} {obj.middle_name} {obj.last_name}".strip()

    def get_id_or_passport(self, obj):
        """
        Show national_id for Libyans, and passport_number for non-Libyans.
        This assumes nationality has a name field to differentiate Libyans.
        """
        if obj.nationality.name == "Libyan" and obj.national_id:
            return {"type": "National ID", "value": obj.national_id}
        elif obj.passport_number:
            return {"type": "Passport Number", "value": obj.passport_number}
        return None  # If neither is provided, return None

    def validate(self, data):
        """
        Ensure either national_id or passport_number is provided and valid.
        """
        national_id = data.get("national_id")
        passport_number = data.get("passport_number")
        nationality = data.get("nationality")

        if nationality.name == "Libyan" and not national_id:
            raise serializers.ValidationError(
                {"national_id": "Libyan nationality requires a National ID."}
            )
        if nationality.name != "Libyan" and not passport_number:
            raise serializers.ValidationError(
                {"passport_number": "Non-Libyan nationality requires a Passport Number."}
            )
        return data

    def create(self, validated_data):
        """
        Automatically set username and password based on national_id or passport_number.
        """
        national_id = validated_data.get("national_id")
        passport_number = validated_data.get("passport_number")

        # Auto-generate username and password
        validated_data["username"] = national_id or passport_number
        validated_data["password"] = national_id or passport_number  # Temporary password

        # Save Patient instance
        patient = super().create(validated_data)
        patient.set_password(validated_data["password"])  # Hash the password
        patient.save()
        return patient