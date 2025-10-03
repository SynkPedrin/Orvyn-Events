from django import forms
from .models import Organizer, Event, Participant, Registration, Talk

class OrganizerForm(forms.ModelForm):
    class Meta:
        model = Organizer
        fields = '__all__'

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type':'date'})
        }

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = '__all__'

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = '__all__'
        widgets = {
            'notes': forms.Textarea(attrs={'rows':2})
        }

class TalkForm(forms.ModelForm):
    class Meta:
        model = Talk
        fields = '__all__'
        widgets = {
            'start_time': forms.TimeInput(attrs={'type':'time'}),
            'end_time': forms.TimeInput(attrs={'type':'time'}),
        }
