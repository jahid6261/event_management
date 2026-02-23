from django.dispatch import receiver
from django.db.models.signals import post_save
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

@receiver(post_save, sender=User)
def send_activation_email(sender, instance, created, **kwargs):
    if created and not instance.is_active:
        uid = urlsafe_base64_encode(force_bytes(instance.pk))
        token = default_token_generator.make_token(instance)
        activation_link = f"{settings.FRONTEND_URL}/users/activate/{uid}/{token}/"

        subject = "Activate Your Account"
        message = f"Hi {instance.username},\n\nPlease click the link below to activate your account:\n{activation_link}\n\nThank you!"
        
        try:
            send_mail(subject, message, settings.EMAIL_HOST_USER, [instance.email])
        except Exception as e:
            print(f" Failed to send email to {instance.email}: {e}")
