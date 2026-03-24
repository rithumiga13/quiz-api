from django.urls import path
from .views import StartAttemptView, SubmitAttemptView

urlpatterns = [
    path('start/', StartAttemptView.as_view()),
    path('<int:pk>/submit/', SubmitAttemptView.as_view()),
]