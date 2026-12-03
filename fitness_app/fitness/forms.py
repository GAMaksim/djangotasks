from django import forms
from .models import Trainer, Member, Session


class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name', 'specialty', 'experience', 'image']
        labels = {
            'name': 'Ism',
            'specialty': 'Mutaxassislik',
            'experience': 'Tajriba (yillarda)',
            'image': 'Surat (rasm)',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Masalan: Ali'}),
            'experience': forms.NumberInput(attrs={'placeholder': 'Masalan: 5'}),
        }


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'phone', 'email', 'membership_type', 'trainer']
        labels = {
            'name': 'Ism',
            'phone': 'Telefon raqam',
            'email': 'Email',
            'membership_type': "A'zolik turi",
            'trainer': 'Shaxsiy trener',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Masalan: Azizbek'}),
            'phone': forms.TextInput(attrs={'placeholder': '+998 90 123 45 67'}),
            'email': forms.EmailInput(attrs={'placeholder': 'aziz@example.com'}),
        }


class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['title', 'trainer', 'members', 'date', 'time', 'duration_minutes', 'description']
        labels = {
            'title': "Mashg'ulot nomi",
            'trainer': 'Trener',
            'members': "Qatnashuvchi a'zolar",
            'date': 'Sana',
            'time': 'Vaqt',
            'duration_minutes': 'Davomiyligi (daqiqa)',
            'description': 'Tavsif',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Masalan: Ertalabki Yoga'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'duration_minutes': forms.NumberInput(attrs={'min': 15, 'step': 5}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': "Mashg'ulot haqida qisqacha..."}),
            'members': forms.CheckboxSelectMultiple(),
        }
