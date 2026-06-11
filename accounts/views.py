from rest_framework.generics import CreateAPIView
from .models import User
from .serializers import UserSerializer

class RegisterView(CreateAPIView):

    queryset = User.objects.all()
    serializer_class = UserSerializer
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class LoginView(APIView):

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            return Response({
                'message': 'Login successful',
                'username': user.username,
                'role': user.role
            })

        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )