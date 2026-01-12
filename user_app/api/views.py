from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from user_app.api.serializers import RegistrationSerializer


@api_view(['POST'])
def logout_view(request):
    """
    Logout the authenticated user by deleting their auth token.
    """
    request.user.auth_token.delete()
    return Response({"detail": "Logout successful"}, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([AllowAny])
def registration_view(request):
    """
    Register a new user.
    Expects: username, email, password (or as defined in RegistrationSerializer)
    Returns: success message, username, email, and auth token.
    """
    serializer = RegistrationSerializer(data=request.data)

    if serializer.is_valid():
        account = serializer.save()
        token, _ = Token.objects.get_or_create(user=account)

        data = {
            "response": "Registration successful",
            "username": account.username,
            "email": account.email,
            "token": token.key
        }
        return Response(data, status=status.HTTP_201_CREATED)

    # Validation failed
    return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
