from django.urls import path
from . import views
from .views import (
    EventListView, EventDetailView, EventCreateView, EventUpdateView, EventDeleteView,
    ParticipantListView, ParticipantCreateView, ParticipantUpdateView, ParticipantDeleteView,
    CategoryListView, CategoryCreateView, CategoryUpdateView, CategoryDeleteView, 
    dashboard
)

urlpatterns = [
    # Dashboard
    path('dashboard/', dashboard, name='dashboard'),

    # Event URLs
        path('event-list/', EventListView.as_view(), name='event-list'),
    path('event/<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('event/create/', EventCreateView.as_view(), name='event-create'),
    path('event/<int:pk>/update/', EventUpdateView.as_view(), name='event-update'),
    path('event/<int:pk>/delete/', EventDeleteView.as_view(), name='event-delete'),
    path('event/<int:event_id>/rsvp/', views.rsvp_event, name='rsvp-event'),
    path('participant/dashboard/', views.participant_dashboard, name='participant-dashboard'),

    # Participant URLs
    path('participants/', ParticipantListView.as_view(), name='participant-list'),
    path('participants/create/', ParticipantCreateView.as_view(), name='participant-create'),
    path('participants/<int:pk>/update/', ParticipantUpdateView.as_view(), name='participant-update'),
    path('participants/<int:pk>/delete/', ParticipantDeleteView.as_view(), name='participant-delete'),

    # Category URLs
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('categories/create/', CategoryCreateView.as_view(), name='category-create'),
    path('categories/<int:pk>/update/', CategoryUpdateView.as_view(), name='category-update'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category-delete'),
]
