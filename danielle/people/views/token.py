from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework import serializers
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema


class LoginRateThrottle(AnonRateThrottle):
    scope = 'login'


class LoginSerializer(serializers.Serializer):
    """Serializer for user login with username and password."""
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    token = serializers.CharField(read_only=True)
    id = serializers.IntegerField(read_only=True)

    def validate(self, attrs):
        """Validate username and password."""
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                raise serializers.ValidationError("Invalid username or password")

            if not user.check_password(password):
                raise serializers.ValidationError("Invalid username or password")

            attrs['user'] = user
        else:
            raise serializers.ValidationError("Must include username and password")

        return attrs


class CustomObtainAuthToken(ObtainAuthToken):
    """Custom token authentication endpoint that accepts JSON requests."""
    authentication_classes = ()
    permission_classes = ()
    throttle_classes = [LoginRateThrottle]
    parser_classes = [JSONParser]
    renderer_classes = [JSONRenderer]
    serializer_class = LoginSerializer

    @extend_schema(
        tags=['Authentication'],
        request=LoginSerializer,
        responses={200: {'type': 'object', 'properties': {'token': {'type': 'string'}, 'id': {'type': 'integer'}}}}
    )
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'id': token.user_id,
        })