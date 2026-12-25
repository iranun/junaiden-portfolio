"""Gumawa ng unang admin account mula sa env vars (para sa Free Render na walang Shell).

Tumatakbo lang ito kapag:
- may BOOTSTRAP_ADMIN_USERNAME at BOOTSTRAP_ADMIN_PASSWORD na naka-set, at
- wala pang superuser sa database.

Kaya ligtas itong iwanang naka-set: hindi nito binabago ang password pagkatapos
mag-login at magpalit ng password sa /admin/password_change/.
"""
from django.conf import settings


def bootstrap_admin():
    username = settings.BOOTSTRAP_ADMIN_USERNAME.strip()
    password = settings.BOOTSTRAP_ADMIN_PASSWORD
    if not username or not password:
        return

    from django.contrib.auth import get_user_model

    User = get_user_model()
    if User.objects.filter(is_superuser=True).exists():
        return

    User.objects.create_superuser(
        username=username,
        email=settings.BOOTSTRAP_ADMIN_EMAIL.strip(),
        password=password,
    )
