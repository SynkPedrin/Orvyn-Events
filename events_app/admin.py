from django.contrib import admin
from .models import Organizer, Event, Participant, Registration, Talk

@admin.register(Organizer)
class OrganizerAdmin(admin.ModelAdmin):
    list_display = ('name','email','phone')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title','date','location','organizer')
    list_filter = ('date','organizer')

@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email','phone')
    search_fields = ('first_name','last_name','email')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('participant','event','registration_date','status')
    list_filter = ('status','event')

@admin.register(Talk)
class TalkAdmin(admin.ModelAdmin):
    list_display = ('title','event','speaker','start_time')
    list_filter = ('event',)
