from django.urls import path
from . import views

urlpatterns = [
    path('', views.EventList.as_view(), name='home'),

    path('organizers/', views.OrganizerList.as_view(), name='organizer_list'),
    path('organizers/add/', views.OrganizerCreate.as_view(), name='organizer_add'),
    path('organizers/<int:pk>/edit/', views.OrganizerUpdate.as_view(), name='organizer_edit'),
    path('organizers/<int:pk>/delete/', views.OrganizerDelete.as_view(), name='organizer_delete'),
    path('organizers/<int:pk>/', views.OrganizerDetail.as_view(), name='organizer_detail'),

    path('events/', views.EventList.as_view(), name='event_list'),
    path('events/add/', views.EventCreate.as_view(), name='event_add'),
    path('events/<int:pk>/edit/', views.EventUpdate.as_view(), name='event_edit'),
    path('events/<int:pk>/delete/', views.EventDelete.as_view(), name='event_delete'),
    path('events/<int:pk>/', views.EventDetail.as_view(), name='event_detail'),

    path('participants/', views.ParticipantList.as_view(), name='participant_list'),
    path('participants/add/', views.ParticipantCreate.as_view(), name='participant_add'),
    path('participants/<int:pk>/edit/', views.ParticipantUpdate.as_view(), name='participant_edit'),
    path('participants/<int:pk>/delete/', views.ParticipantDelete.as_view(), name='participant_delete'),
    path('participants/<int:pk>/', views.ParticipantDetail.as_view(), name='participant_detail'),

    path('registrations/', views.RegistrationList.as_view(), name='registration_list'),
    path('registrations/add/', views.RegistrationCreate.as_view(), name='registration_add'),
    path('registrations/<int:pk>/edit/', views.RegistrationUpdate.as_view(), name='registration_edit'),
    path('registrations/<int:pk>/delete/', views.RegistrationDelete.as_view(), name='registration_delete'),
    path('registrations/<int:pk>/', views.RegistrationDetail.as_view(), name='registration_detail'),

    path('talks/', views.TalkList.as_view(), name='talk_list'),
    path('talks/add/', views.TalkCreate.as_view(), name='talk_add'),
    path('talks/<int:pk>/edit/', views.TalkUpdate.as_view(), name='talk_edit'),
    path('talks/<int:pk>/delete/', views.TalkDelete.as_view(), name='talk_delete'),
    path('talks/<int:pk>/', views.TalkDetail.as_view(), name='talk_detail'),
]
