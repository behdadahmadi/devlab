from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TextSerializer


# Create your views here.


@api_view(["GET"])
def health(request):
    return Response({"status":"ok"})


@api_view(["POST"])
def word_count(request):
    s = TextSerializer(data=request.data)
    s.is_valid(raise_exception=True)
    text = s.validated_data["text"]
    return Response({"characters":len(text), "words": len(text.split())})
