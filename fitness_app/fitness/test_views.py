import datetime
import pytest
from django.contrib.auth.models import User
from fitness.models import Trainer, Specialty, Member, Session


@pytest.mark.django_db
def test_home_page_status_code(client):
    response = client.get('/')
    assert response.status_code == 200


@pytest.mark.django_db
def test_login_page_status_code(client):
    response = client.get('/login/')
    assert response.status_code == 200


@pytest.mark.django_db
def test_api_fitness_list(client):
    response = client.get('/api/fitness/')
    assert response.status_code == 200


@pytest.mark.django_db
def test_protected_pages_redirect_anonymous(client):
    for url in ('/trainers/', '/members/', '/sessions/'):
        response = client.get(url)
        assert response.status_code == 302
        assert '/login/' in response.url


@pytest.mark.django_db
def test_trainer_list_authenticated(client):
    user = User.objects.create_user(username='testuser', password='password123')
    client.force_login(user)

    response = client.get('/trainers/')
    assert response.status_code == 200


@pytest.mark.django_db
def test_trainer_detail_status_code(client):
    specialty = Specialty.objects.create(name="Fitnes")
    trainer = Trainer.objects.create(name="Sardor", specialty=specialty, experience=3)

    response = client.get(f'/trainers/{trainer.pk}/')
    assert response.status_code == 200
    assert "Sardor" in response.content.decode('utf-8')


@pytest.mark.django_db
def test_member_create_and_edit_views(client):
    user = User.objects.create_user(username='admin_test', password='password123')
    client.force_login(user)
    trainer = Trainer.objects.create(name="Jasur", experience=5)

    create_resp = client.post('/members/create/', {
        'name': 'Kamol',
        'phone': '+998901112233',
        'email': 'kamol@example.com',
        'membership_type': 'vip',
        'trainer': trainer.pk,
    })
    assert create_resp.status_code == 302
    member = Member.objects.get(name='Kamol')

    edit_resp = client.post(f'/members/{member.pk}/edit/', {
        'name': 'Kamoljon',
        'phone': '+998901112233',
        'email': 'kamol@example.com',
        'membership_type': 'vip',
        'trainer': trainer.pk,
    })
    assert edit_resp.status_code == 302
    member.refresh_from_db()
    assert member.name == 'Kamoljon'


@pytest.mark.django_db
def test_session_list_and_create(client):
    user = User.objects.create_user(username='session_user', password='password123')
    client.force_login(user)
    trainer = Trainer.objects.create(name="Nodir", experience=7)

    resp = client.post('/sessions/create/', {
        'title': 'Kuch mashqi',
        'trainer': trainer.pk,
        'date': datetime.date(2026, 12, 10).isoformat(),
        'time': '18:00',
        'duration_minutes': 90,
        'description': 'Asosiy zalda',
    })
    assert resp.status_code == 302
    assert Session.objects.filter(title='Kuch mashqi').exists()

    list_resp = client.get('/sessions/')
    assert list_resp.status_code == 200
    assert 'Kuch mashqi' in list_resp.content.decode('utf-8')
