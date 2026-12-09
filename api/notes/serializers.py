from rest_framework import serializers




#Validator

class NoteInputSerializer(serializers.Serializer):

    #Maximum length of title
    title = serializers.CharField(max_length = 200)  

    #Note body can be blank wit defualt of "" (nothing inside)
    body = serializers.CharField(allow_blank = True, default = "")

    #Tags are list with each item inside maximum length of 50 characters
    tags = serializers.ListField(child = serializers.CharField(max_length = 50),default=list)