from django.db import connection
from rest_framework.response import Response
from rest_framework.views import APIView


class HealthCheckView(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request):
        db_healthy = True

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
        except Exception:
            db_healthy = False

        status_code = 200 if db_healthy else 503

        return Response(
            {
                "status": "ok" if db_healthy else "error",
                "database": "connected" if db_healthy else "unavailable",
            },
            status=status_code,
        )