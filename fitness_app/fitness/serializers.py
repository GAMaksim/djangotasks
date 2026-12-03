from rest_framework import serializers
from .models import Trainer, Specialty, Member, Session


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = ['id', 'name']


class TrainerSerializer(serializers.ModelSerializer):
    specialty_name = serializers.CharField(source='specialty.name', read_only=True)

    class Meta:
        model = Trainer
        fields = ['id', 'name', 'specialty', 'specialty_name', 'experience', 'image']


class MemberSerializer(serializers.ModelSerializer):
    trainer_name = serializers.CharField(source='trainer.name', read_only=True)

    class Meta:
        model = Member
        fields = ['id', 'name', 'phone', 'email', 'membership_type', 'trainer', 'trainer_name', 'joined_at']


class SessionSerializer(serializers.ModelSerializer):
    trainer_name = serializers.CharField(source='trainer.name', read_only=True)

    class Meta:
        model = Session
        fields = ['id', 'title', 'trainer', 'trainer_name', 'members', 'date', 'time', 'duration_minutes', 'description']
