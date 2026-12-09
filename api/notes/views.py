from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView

from .repository import get_repository
from .serializers import NoteInputSerializer


# For return array of our notes
class NoteListView(APIView):
    def get(self, request):
        tag = request.query_params.get("tag")
        return Response(get_repository().list_notes(tag=tag))

    def post(self, request):
        s = NoteInputSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        note = get_repository().create(**s.validated_data)
        return Response(note, status=status.HTTP_201_CREATED)


# For get,update and delete any note based on note_id
class NoteDetailView(APIView):
    def get(self, request, note_id):
        note = get_repository().get(note_id)
        if note is None:
            raise NotFound("Note not found")
        return Response(note)

    def patch(self, request, note_id):
        s = NoteInputSerializer(data=request.data, partial=True)
        s.is_valid(raise_exception=True)
        note = get_repository().update(note_id, s.validated_data)
        if note is None:
            raise NotFound("Note not found")
        return Response(note)

    def delete(self, request, note_id):
        if not get_repository().delete(note_id):
            raise NotFound("Note not found")

        return Response(status=status.HTTP_204_NO_CONTENT)
