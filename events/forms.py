from django import forms
from .models import Event, Participant, Category,EventImage

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'date', 'time', 'location', 'Category']

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['name', 'email', 'events']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']
class EventImageForm(forms.ModelForm):
    class Meta:
        model = EventImage
        fields = ['image']