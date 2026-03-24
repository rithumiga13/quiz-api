from rest_framework import serializers
from .models import Attempt, Answer


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['question', 'selected_answer']   # ✅ only required fields


class AttemptSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)  # ✅ IMPORTANT FIX

    class Meta:
        model = Attempt
        fields = '__all__'
        read_only_fields = ['user', 'score']