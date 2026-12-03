from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from rest_framework import viewsets
from .models import Trainer, Member, Session
from .forms import TrainerForm, MemberForm, SessionForm
from .serializers import TrainerSerializer, MemberSerializer, SessionSerializer


# ===== YORDAMCHI FUNKSIYALAR (CRUD) =====

def _handle_form(request, form_class, redirect_name, title, back_url, instance=None):
    """Create va Update view'lar uchun umumiy forma qayta ishlovchi."""
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            return redirect(redirect_name)
    else:
        form = form_class(instance=instance)
    return render(request, 'fitness/form.html', {
        'form': form,
        'title': title,
        'back_url': back_url,
    })


def _handle_delete(request, model, pk, redirect_name, cancel_url, label):
    """Delete view'lar uchun umumiy tasdiqlash qayta ishlovchi."""
    obj = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect(redirect_name)
    return render(request, 'fitness/confirm_delete.html', {
        'object': obj,
        'label': label,
        'cancel_url': cancel_url,
    })


# ===== BOSH SAHIFA (Dashboard) =====

def home(request):
    context = {
        'trainers_count': Trainer.objects.count(),
        'members_count': Member.objects.count(),
        'sessions_count': Session.objects.count(),
        'upcoming_sessions': Session.objects.select_related('trainer').all()[:5],
    }
    return render(request, 'fitness/home.html', context)


# ===== TRENERLAR (Trainer CRUD) =====

@login_required
def trainer_list(request):
    trainers = Trainer.objects.select_related('specialty').all()
    return render(request, 'fitness/trainer_list.html', {'trainers': trainers})


class TrainerListView(ListView):
    model = Trainer
    template_name = 'fitness/trainer_list.html'
    context_object_name = 'trainers'


def trainer_detail(request, pk):
    trainer = get_object_or_404(
        Trainer.objects.select_related('specialty').prefetch_related('members', 'sessions'),
        pk=pk,
    )
    return render(request, 'fitness/trainer_detail.html', {'trainer': trainer})


class TrainerDetailView(DetailView):
    model = Trainer
    template_name = 'fitness/trainer_detail.html'
    context_object_name = 'trainer'


@login_required
def trainer_create(request):
    return _handle_form(
        request, TrainerForm, 'trainer_list',
        "Yangi trener qo'shish", 'trainer_list',
    )


@login_required
def trainer_update(request, pk):
    trainer = get_object_or_404(Trainer, pk=pk)
    return _handle_form(
        request, TrainerForm, 'trainer_list',
        f"Trenerni tahrirlash: {trainer.name}", 'trainer_list', instance=trainer,
    )


@login_required
def trainer_delete(request, pk):
    return _handle_delete(
        request, Trainer, pk, 'trainer_list', 'trainer_list', 'trener',
    )


# ===== A'ZOLAR (Member CRUD) =====

@login_required
def member_list(request):
    members = Member.objects.select_related('trainer').all()
    return render(request, 'fitness/member_list.html', {'members': members})


@login_required
def member_detail(request, pk):
    member = get_object_or_404(
        Member.objects.select_related('trainer').prefetch_related('sessions'),
        pk=pk,
    )
    return render(request, 'fitness/member_detail.html', {'member': member})


@login_required
def member_create(request):
    return _handle_form(
        request, MemberForm, 'member_list',
        "Yangi a'zo qo'shish", 'member_list',
    )


@login_required
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return _handle_form(
        request, MemberForm, 'member_list',
        f"A'zoni tahrirlash: {member.name}", 'member_list', instance=member,
    )


@login_required
def member_delete(request, pk):
    return _handle_delete(
        request, Member, pk, 'member_list', 'member_list', "a'zo",
    )


# ===== MASHG'ULOTLAR (Session CRUD) =====

@login_required
def session_list(request):
    sessions = Session.objects.select_related('trainer').prefetch_related('members').all()
    return render(request, 'fitness/session_list.html', {'sessions': sessions})


@login_required
def session_detail(request, pk):
    session = get_object_or_404(
        Session.objects.select_related('trainer').prefetch_related('members'),
        pk=pk,
    )
    return render(request, 'fitness/session_detail.html', {'session': session})


@login_required
def session_create(request):
    return _handle_form(
        request, SessionForm, 'session_list',
        "Yangi mashg'ulot qo'shish", 'session_list',
    )


@login_required
def session_update(request, pk):
    session = get_object_or_404(Session, pk=pk)
    return _handle_form(
        request, SessionForm, 'session_list',
        f"Mashg'ulotni tahrirlash: {session.title}", 'session_list', instance=session,
    )


@login_required
def session_delete(request, pk):
    return _handle_delete(
        request, Session, pk, 'session_list', 'session_list', "mashg'ulot",
    )


# ===== AUTENTIFIKATSIYA =====

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


# ===== REST API (DRF) =====

class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.select_related('specialty').all()
    serializer_class = TrainerSerializer


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.select_related('trainer').all()
    serializer_class = MemberSerializer


class SessionViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.select_related('trainer').prefetch_related('members').all()
    serializer_class = SessionSerializer
