from django.urls import path
from . import views
from .views import RegisterView, activate_user,LoginView, LogoutView, AdminDashboardView, OrganizerDashboardView, ParticipantDashboardView, ProfileView, EditProfileView, ChangePasswordView

urlpatterns = [
      path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

 
    path('activate/<uidb64>/<token>/', views.activate_user, name='activate'),
    
   path('admin-dashboard/', AdminDashboardView.as_view(), name='admin-dashboard'),
    path('organizer-dashboard/', OrganizerDashboardView.as_view(), name='organizer-dashboard'),
    path('participant-dashboard/', ParticipantDashboardView.as_view(), name='participant-dashboard'),
    path('activate/<int:user_id>/<str:token>/', activate_user),
        path('manage-groups/', views.manage_groups, name='manage-groups'),
    path('delete-group/<int:group_id>/', views.delete_group, name='delete-group'),
     path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/edit/', EditProfileView.as_view(), name='edit-profile'),
    path('profile/change-password/', ChangePasswordView.as_view(), name='change-password'),

]
