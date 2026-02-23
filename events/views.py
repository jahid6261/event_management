from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.db.models import Count
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Event, Participant, Category, EventImage
from .forms import EventForm, ParticipantForm, CategoryForm, EventImageForm
import datetime


# EVENT VIEWS


class EventListView(ListView):
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'events'

class EventDetailView(DetailView):
    model = Event
    template_name = 'events/event_detail.html'
    context_object_name = 'event'

class EventCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Event
    form_class = EventForm
    template_name = 'events/event_form.html'
    success_url = reverse_lazy('event-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, "Event created successfully!")
        return super().form_valid(form)

class EventUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'events/event_form.html'
    success_url = reverse_lazy('event-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class EventDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Event
    template_name = 'events/event_confirm_delete.html'
    success_url = reverse_lazy('event-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

@login_required
def upload_event_image(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    try:
        event_image = event.image
    except EventImage.DoesNotExist:
        event_image = None

    if request.method == 'POST':
        form = EventImageForm(request.POST, request.FILES, instance=event_image)
        if form.is_valid():
            image_obj = form.save(commit=False)
            image_obj.event = event
            image_obj.save()
            messages.success(request, "Event image uploaded successfully!")
            return redirect('event-detail', pk=event.id)
    else:
        form = EventImageForm(instance=event_image)

    return render(request, 'events/upload_image.html', {'form': form, 'event': event})



# PARTICIPANT VIEWS


class ParticipantListView(ListView):
    model = Participant
    template_name = 'events/participant_list.html'
    context_object_name = 'participants'

class ParticipantCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Participant
    form_class = ParticipantForm
    template_name = 'events/participant_form.html'
    success_url = reverse_lazy('participant-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class ParticipantUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Participant
    form_class = ParticipantForm
    template_name = 'events/participant_form.html'
    success_url = reverse_lazy('participant-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class ParticipantDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Participant
    template_name = 'events/participant_confirm_delete.html'
    success_url = reverse_lazy('participant-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser



# CATEGORY VIEWS


class CategoryListView(ListView):
    model = Category
    template_name = 'events/category_list.html'
    context_object_name = 'categories'

class CategoryCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'events/category_form.html'
    success_url = reverse_lazy('category-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class CategoryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'events/category_form.html'
    success_url = reverse_lazy('category-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class CategoryDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Category
    template_name = 'events/category_confirm_delete.html'
    success_url = reverse_lazy('category-list')
    login_url = 'login'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser



# DASHBOARD & RSVP


@login_required
def dashboard(request):
    total_events = Event.objects.count()
    upcoming_events = Event.objects.filter(date__gte=datetime.date.today()).count()
    past_events = Event.objects.filter(date__lt=datetime.date.today()).count()
    total_participants = Participant.objects.aggregate(total=Count('id'))['total']
    todays_events = Event.objects.filter(date=datetime.date.today())

    context = {
        'total_events': total_events,
        'upcoming_events': upcoming_events,
        'past_events': past_events,
        'total_participants': total_participants,
        'todays_events': todays_events
    }
    return render(request, 'events/dashboard.html', context)


@login_required
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.user in event.participants.all():
        messages.error(request, "You have already RSVP’d for this event.")
    else:
        event.participants.add(request.user)
        messages.success(request, "RSVP successful! Confirmation email sent.")
    return redirect('event-detail', pk=event.id)


@login_required
def participant_dashboard(request):
    rsvped_events = request.user.events.all()
    context = {'events': rsvped_events}
    return render(request, 'users/participant_dashboard.html', context)
