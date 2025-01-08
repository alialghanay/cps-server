from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from user.models import Patient, Admin, Doctor, Reception
from core.adapter import camel_to_snake

class ToggleUserStatusView(APIView):
    """
    API View to activate or deactivate a user for all user models using true/false.
    """

    def post(self, request, *args, **kwargs):
        # Extract user_id from the URL
        user_id = kwargs.get("user_id")

        # Convert camelCase keys to snake_case
        request_data = {camel_to_snake(k): v for k, v in request.data.items()}

        # Get "is_active" boolean from the transformed request data
        is_active = request_data.get("is_active")

        if is_active is None:
            return Response(
                {"error": "is_active field is required and should be true or false."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # List of all user models to check
        user_models = [Patient, Admin, Doctor, Reception]

        for model in user_models:
            try:
                # Find user by ID in the current model
                user = model.objects.get(pk=user_id)

                # Set is_active status based on the input
                user.is_active = is_active
                user.save()

                # Respond with success message
                status_message = "activated" if is_active else "deactivated"
                return Response(
                    {"detail": f"User {user.username} {status_message} successfully."},
                    status=status.HTTP_200_OK,
                )

            except model.DoesNotExist:
                # If user isn't found in this model, continue to the next model
                continue

        # If no user is found in any model, return 404
        return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)