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


@api_view(["GET"])
def reverse(request):

    # query = request.query_params["text"]
    # if len(query) != 0:
    #     reversed_query = query[::-1]
    #     return Response({"reversed_text":reversed_query})
    # else:
    #     return Response(status=400)


    # // using text serializer
    s = TextSerializer(data=request.query_params)
    s.is_valid(raise_exception=True)
    reversed_query = s.validated_data["text"][::-1]
    return Response({"reversed_text":reversed_query})