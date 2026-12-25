from pathlib import Path

import django
from django.conf import settings
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path, re_path
from django.views.static import serve

from portfolio.bootstrap_admin import bootstrap_admin

# One-time admin creation kapag una nang nag-deploy (walang Shell na kailangan).
try:
    bootstrap_admin()
except Exception:
    # Baka hindi pa umiiral ang auth_user table habang nasa build/migrate stage.
    pass

urlpatterns = [
    path("admin/", admin.site.urls),
    # Custom styled login + built-in password reset (secure, may token)
    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path(
        "accounts/logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),
    path(
        "accounts/password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="registration/password_reset_form.html",
            email_template_name="registration/password_reset_email.html",
            subject_template_name="registration/password_reset_subject.txt",
            success_url="/accounts/password-reset/done/",
        ),
        name="password_reset",
    ),
    path(
        "accounts/password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="registration/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "accounts/reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="registration/password_reset_confirm.html",
            success_url="/accounts/reset/complete/",
        ),
        name="password_reset_confirm",
    ),
    path(
        "accounts/reset/complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="registration/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    path("", include("portfolio.urls")),
]

# Fallback: direktang i-serve ang CSS/JS kahit hindi mahanap ng WhiteNoise
# ang collectstatic output (kapag DEBUG=False sa deployment).
_ADMIN_STATIC = Path(django.__file__).parent / "contrib" / "admin" / "static" / "admin"
urlpatterns += [
    re_path(
        r"^static/admin/(?P<path>.*)$",
        serve,
        {"document_root": _ADMIN_STATIC},
    ),
    re_path(
        r"^static/(?P<path>.*)$",
        serve,
        {"document_root": settings.BASE_DIR / "static"},
    ),
]
