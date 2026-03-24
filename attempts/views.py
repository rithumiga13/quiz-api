from rest_framework import generics, permissions
from django.utils.timezone import now
from .models import Attempt, Answer
from .serializers import AttemptSerializer
from quizzes.models import Question


class StartAttemptView(generics.CreateAPIView):
    serializer_class = AttemptSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Attempt.objects.all()   # ✅ ADD THIS

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SubmitAttemptView(generics.UpdateAPIView):
    serializer_class = AttemptSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Attempt.objects.all()   # ✅ THIS IS THE FIX

    def perform_update(self, serializer):
        attempt = serializer.save(completed_at=now())

        correct = 0
        total = 0

        answers_data = self.request.data.get("answers", [])

        for ans in answers_data:
            question = Question.objects.get(id=ans["question"])
            is_correct = ans["selected_answer"] == question.correct_answer

            Answer.objects.create(
                attempt=attempt,
                question=question,
                selected_answer=ans["selected_answer"],
                is_correct=is_correct
            )

            if is_correct:
                correct += 1
            total += 1

        attempt.score = (correct / total) * 100 if total > 0 else 0
        attempt.save()