from django.shortcuts import render
from events.models import Event

def home(request):
    events = Event.objects.all()
    return render(request, 'home.html', {'events': events})
