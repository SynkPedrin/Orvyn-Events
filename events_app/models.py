from django.db import models

class Organizer(models.Model):
    name = models.CharField('Nome', max_length=200)
    email = models.EmailField('Email', blank=True, null=True)
    phone = models.CharField('Telefone', max_length=50, blank=True)
    description = models.TextField('Descrição', blank=True)

    def __str__(self):
        return self.name

class Event(models.Model):
    title = models.CharField('Título', max_length=200)
    date = models.DateField('Data')
    location = models.CharField('Local', max_length=200)
    description = models.TextField('Descrição', blank=True)
    organizer = models.ForeignKey(Organizer, on_delete=models.CASCADE, related_name='events')

    def __str__(self):
        return f"{self.title} ({self.date})"

class Participant(models.Model):
    first_name = models.CharField('Nome', max_length=100)
    last_name = models.CharField('Sobrenome', max_length=100, blank=True)
    email = models.EmailField('Email')
    phone = models.CharField('Telefone', max_length=50, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip()

class Registration(models.Model):
    STATUS_CHOICES = [
        ('P', 'Pendente'),
        ('C', 'Confirmada'),
        ('X', 'Cancelada'),
    ]
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name='registrations')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    registration_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField('Status', max_length=1, choices=STATUS_CHOICES, default='P')
    notes = models.TextField('Observações', blank=True)

    class Meta:
        unique_together = ('participant', 'event')

    def __str__(self):
        return f"{self.participant} -> {self.event}"

class Talk(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='talks')
    title = models.CharField('Título', max_length=200)
    speaker = models.CharField('Palestrante', max_length=200, blank=True)
    start_time = models.TimeField('Início', blank=True, null=True)
    end_time = models.TimeField('Fim', blank=True, null=True)
    description = models.TextField('Descrição', blank=True)

    def __str__(self):
        return f"{self.title} ({self.event.title})"
