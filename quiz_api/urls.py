from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView
from django.http import HttpResponse

def home(request):
    return HttpResponse("Quiz API is running 🚀")

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    # ✅ LOGIN API
    path('api/login/', TokenObtainPairView.as_view()),

    # ✅ QUIZ & ATTEMPT ROUTES
    path('api/quizzes/', include('quizzes.urls')),
    path('api/attempts/', include('attempts.urls')),
]