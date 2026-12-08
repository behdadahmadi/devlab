from django.urls import path

from . import views

urlpatterns = [
    path("health/",view=views.health,name="health"),
    path("word-count/", view=views.word_count,name="word-count")
]