from django.views import View
from django.views.generic import TemplateView, UpdateView
from django.shortcuts import render, redirect, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .decorators import group_required
from django.contrib.auth.models import Group
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from django.contrib.auth.tokens import default_token_generator
from django.shortcuts import redirect, HttpResponse
from django.contrib.auth.views import PasswordChangeView, PasswordResetView, PasswordResetConfirmView
from .forms import CustomUserCreationForm, CustomLoginForm, EditProfileForm, CustomPasswordChangeForm, CustomPasswordResetForm, CustomPasswordResetConfirmForm
from .decorators import group_required
from events.models import Event, Category
from django.contrib.auth import get_user_model
from django.urls import reverse_lazy

User = get_user_model()

# Register
class RegisterView(View):
    def get(self, request):
        form = CustomUserCreationForm()
        return render(request, 'registration/register.html', {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data.get('password1'))
            user.is_active = False  
            user.save()
            messages.success(request, 'Activation email sent. Check your inbox.')
            return redirect('login')
        return render(request, 'registration/register.html', {'form': form})

# Login
class LoginView(View):
    def get(self, request):
        form = CustomLoginForm()
        next_url = request.GET.get('next', '')  
        return render(request, 'registration/login.html', {'form': form, 'next': next_url})

    def post(self, request):
        form = CustomLoginForm(request, data=request.POST)
        next_url = request.POST.get('next', '') 
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            if next_url:
                return redirect(next_url)
          
            if user.groups.filter(name='Admin').exists():
                return redirect('admin-dashboard')
            elif user.groups.filter(name='Organizer').exists():
                return redirect('organizer-dashboard')
            else:
                return redirect('participant-dashboard')
        return render(request, 'registration/login.html', {'form': form, 'next': next_url})
# Logout
class LogoutView(View):
    def post(self, request):
        logout(request)
        return redirect('login')

# dashboard
@login_required
@group_required('Admin')
def manage_groups(request):
    groups = Group.objects.all()
    return render(request, 'users/manage_groups.html', {'groups': groups})

@login_required
@group_required('Admin')
def delete_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    if request.method == "POST":
        group.delete()
        messages.success(request, f'Group "{group.name}" has been deleted.')
        return redirect('manage-groups')
    return render(request, 'users/confirm_delete_group.html', {'group': group})
@method_decorator([login_required, group_required('Admin')], name='dispatch')
class AdminDashboardView(TemplateView):
    template_name = 'users/admin_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_events'] = Event.objects.count()
        context['total_participants'] = User.objects.filter(groups__name='Participant').count()
        context['total_categories'] = Category.objects.count()
        return context

@method_decorator([login_required, group_required('Organizer')], name='dispatch')
class OrganizerDashboardView(TemplateView):
    template_name = 'users/organizer_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['events'] = Event.objects.filter(organizer=self.request.user)
        return context

@method_decorator([login_required, group_required('Participant')], name='dispatch')
class ParticipantDashboardView(TemplateView):
    template_name = 'users/participant_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['rsvp_events'] = self.request.user.rsvp_events.all()
        return context


def activate_user(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return redirect('login')  
    else:
        return HttpResponse('Activation link is invalid or expired.')
# profile
@method_decorator(login_required, name='dispatch')
class ProfileView(TemplateView):
    template_name = 'users/profile.html'

@method_decorator(login_required, name='dispatch')
class EditProfileView(UpdateView):
    model = User
    form_class = EditProfileForm
    template_name = 'users/edit_profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user

@method_decorator(login_required, name='dispatch')
class ChangePasswordView(PasswordChangeView):
    form_class = CustomPasswordChangeForm
    template_name = 'users/change_password.html'
    success_url = reverse_lazy('profile')
