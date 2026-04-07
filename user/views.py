from django.shortcuts import render
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenRefreshView as SimpleJWTView
from rest_framework import generics, status

from user.serializers import RegisterSerializer, LoginSerializer


# Create your views here.

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response(
            {
                'message': 'User created successfully',
                'data': {
                    'username': user.username,
                    'email': user.email,
                    'phone': user.phone,
                    'address': user.address,
                }
            }, status=status.HTTP_201_CREATED
        )


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class RefreshTokenView(SimpleJWTView):
    pass
