from django.urls import reverse_lazy
from django.views import generic
from .models import Organizer, Event, Participant, Registration, Talk
from .forms import OrganizerForm, EventForm, ParticipantForm, RegistrationForm, TalkForm

# Organizer Views
class OrganizerList(generic.ListView):
    model = Organizer
    template_name = 'events_app/organizer_list.html'
    context_object_name = 'organizers'

class OrganizerCreate(generic.CreateView):
    model = Organizer
    form_class = OrganizerForm
    template_name = 'events_app/organizer_form.html'
    success_url = reverse_lazy('organizer_list')

class OrganizerUpdate(generic.UpdateView):
    model = Organizer
    form_class = OrganizerForm
    template_name = 'events_app/organizer_form.html'
    success_url = reverse_lazy('organizer_list')

class OrganizerDelete(generic.DeleteView):
    model = Organizer
    template_name = 'events_app/organizer_confirm_delete.html'
    success_url = reverse_lazy('organizer_list')

class OrganizerDetail(generic.DetailView):
    model = Organizer
    template_name = 'events_app/organizer_detail.html'

# Event Views
class EventList(generic.ListView):
    model = Event
    template_name = 'events_app/event_list.html'
    context_object_name = 'events'

class EventCreate(generic.CreateView):
    model = Event
    form_class = EventForm
    template_name = 'events_app/event_form.html'
    success_url = reverse_lazy('event_list')

class EventUpdate(generic.UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'events_app/event_form.html'
    success_url = reverse_lazy('event_list')

class EventDelete(generic.DeleteView):
    model = Event
    template_name = 'events_app/event_confirm_delete.html'
    success_url = reverse_lazy('event_list')

class EventDetail(generic.DetailView):
    model = Event
    template_name = 'events_app/event_detail.html'

# Participant Views
class ParticipantList(generic.ListView):
    model = Participant
    template_name = 'events_app/participant_list.html'
    context_object_name = 'participants'

class ParticipantCreate(generic.CreateView):
    model = Participant
    form_class = ParticipantForm
    template_name = 'events_app/participant_form.html'
    success_url = reverse_lazy('participant_list')

class ParticipantUpdate(generic.UpdateView):
    model = Participant
    form_class = ParticipantForm
    template_name = 'events_app/participant_form.html'
    success_url = reverse_lazy('participant_list')

class ParticipantDelete(generic.DeleteView):
    model = Participant
    template_name = 'events_app/participant_confirm_delete.html'
    success_url = reverse_lazy('participant_list')

class ParticipantDetail(generic.DetailView):
    model = Participant
    template_name = 'events_app/participant_detail.html'

# Registration Views
class RegistrationList(generic.ListView):
    model = Registration
    template_name = 'events_app/registration_list.html'
    context_object_name = 'registrations'

class RegistrationCreate(generic.CreateView):
    model = Registration
    form_class = RegistrationForm
    template_name = 'events_app/registration_form.html'
    success_url = reverse_lazy('registration_list')

class RegistrationUpdate(generic.UpdateView):
    model = Registration
    form_class = RegistrationForm
    template_name = 'events_app/registration_form.html'
    success_url = reverse_lazy('registration_list')

class RegistrationDelete(generic.DeleteView):
    model = Registration
    template_name = 'events_app/registration_confirm_delete.html'
    success_url = reverse_lazy('registration_list')

class RegistrationDetail(generic.DetailView):
    model = Registration
    template_name = 'events_app/registration_detail.html'

# Talk Views
class TalkList(generic.ListView):
    model = Talk
    template_name = 'events_app/talk_list.html'
    context_object_name = 'talks'

class TalkCreate(generic.CreateView):
    model = Talk
    form_class = TalkForm
    template_name = 'events_app/talk_form.html'
    success_url = reverse_lazy('talk_list')

class TalkUpdate(generic.UpdateView):
    model = Talk
    form_class = TalkForm
    template_name = 'events_app/talk_form.html'
    success_url = reverse_lazy('talk_list')

class TalkDelete(generic.DeleteView):
    model = Talk
    template_name = 'events_app/talk_confirm_delete.html'
    success_url = reverse_lazy('talk_list')

class TalkDetail(generic.DetailView):
    model = Talk
    template_name = 'events_app/talk_detail.html'

