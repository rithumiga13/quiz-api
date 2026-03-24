from rest_framework import generics, permissions
from .models import Quiz, Question
from .serializers import QuizSerializer, QuestionSerializer
from .utils import generate_questions


class CreateQuizView(generics.CreateAPIView):
    serializer_class = QuizSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        quiz = serializer.save(user=self.request.user)

        questions = generate_questions(
            quiz.topic,
            quiz.difficulty,
            quiz.question_count
        )

        for q in questions:
            Question.objects.create(quiz=quiz, **q)


class QuizListView(generics.ListAPIView):
    serializer_class = QuizSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Quiz.objects.filter(user=self.request.user)


class QuestionListView(generics.ListAPIView):
    serializer_class = QuestionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Question.objects.filter(quiz_id=self.kwargs['quiz_id'])