from django.urls import path

from . import views

urlpatterns = [
    path("", view=views.NoteListView.as_view(), name="note-list"),
    path("<str:note_id>/", view=views.NoteDetailView.as_view(), name="note-detail"),
]
