from django.http.response import JsonResponse
from rest_framework.decorators import action
from rest_framework.views import APIView

class TestView(APIView):
    def get(self, request):
        return JsonResponse({"name": "hqh", "age": 23})