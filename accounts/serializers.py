from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'role', 'created_at']

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            role=validated_data.get('role', 'client')
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
