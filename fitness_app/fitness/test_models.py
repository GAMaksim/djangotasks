import datetime
import pytest
from fitness.models import Trainer, Specialty, Member, Session


@pytest.mark.django_db
def test_trainer_create():
    specialty = Specialty.objects.create(name="Yoga")
    trainer = Trainer.objects.create(name="Ali", specialty=specialty, experience=5)

    assert trainer.name == "Ali"
    assert trainer.specialty.name == "Yoga"
    assert trainer.experience == 5
    assert str(trainer) == "Ali"


@pytest.mark.django_db
def test_member_create():
    trainer = Trainer.objects.create(name="Bobur", experience=4)
    member = Member.objects.create(
        name="Aziz",
        phone="+998901234567",
        membership_type="premium",
        trainer=trainer,
    )

    assert member.name == "Aziz"
    assert member.trainer == trainer
    assert str(member) == "Aziz (Premium)"


@pytest.mark.django_db
def test_session_create():
    trainer = Trainer.objects.create(name="Dilshod", experience=6)
    member = Member.objects.create(name="Malika", phone="+998907654321")
    session = Session.objects.create(
        title="Ertalabki Yoga",
        trainer=trainer,
        date=datetime.date(2026, 12, 5),
        time=datetime.time(9, 0),
        duration_minutes=60,
    )
    session.members.add(member)

    assert session.title == "Ertalabki Yoga"
    assert session.trainer == trainer
    assert session.members.count() == 1
    assert "Ertalabki Yoga" in str(session)
