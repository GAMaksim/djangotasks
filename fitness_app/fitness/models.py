from django.db import models


class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Specialties'


class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.ForeignKey(
        Specialty,
        on_delete=models.CASCADE,
        related_name='trainers',
        null=True,
        blank=True,
    )
    experience = models.PositiveIntegerField()  # yillarda
    image = models.ImageField(upload_to='trainers/', null=True, blank=True)

    def __str__(self):
        return self.name


class Member(models.Model):
    MEMBERSHIP_CHOICES = [
        ('standard', 'Standard'),
        ('premium', 'Premium'),
        ('vip', 'VIP'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    membership_type = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES,
        default='standard',
    )
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.SET_NULL,
        related_name='members',
        null=True,
        blank=True,
    )
    joined_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_membership_type_display()})"


class Session(models.Model):
    title = models.CharField(max_length=150)
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.CASCADE,
        related_name='sessions',
    )
    members = models.ManyToManyField(
        Member,
        related_name='sessions',
        blank=True,
    )
    date = models.DateField()
    time = models.TimeField()
    duration_minutes = models.PositiveIntegerField(default=60)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['date', 'time']

    def __str__(self):
        return f"{self.title} — {self.date} ({self.trainer.name})"
