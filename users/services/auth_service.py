from django.contrib.auth import get_user_model

User = get_user_model()


class AuthService:

    @staticmethod
    def create_user(email: str, password: str):
        return User.objects.create_user(email=email, password=password)