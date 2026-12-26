#!/usr/bin/env bash
set -e
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Optional one-time password reset during deploy (useful on Render Free w/o Shell).
# Set RESET_ADMIN_PASSWORD in Render Environment, deploy once, then remove it.
if [ -n "${RESET_ADMIN_PASSWORD:-}" ]; then
  python manage.py reset_admin_password --username "${RESET_ADMIN_USERNAME:-admin}" --new-password "$RESET_ADMIN_PASSWORD"
  echo "Admin password reset applied from RESET_ADMIN_PASSWORD."
fi
