from django.urls import path
from .views import CreateQuizView, QuizListView, QuestionListView

urlpatterns = [
    path('', QuizListView.as_view()),
    path('create/', CreateQuizView.as_view()),
    path('<int:quiz_id>/questions/', QuestionListView.as_view()),
]