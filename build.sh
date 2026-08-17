#!/usr/bin/env bash
# Render build script
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate

# Render's free tier has no Shell/SSH access, so the first admin login is
# created here during the build instead, from environment variables you set
# in the Render dashboard (Environment tab). Safe to leave these env vars in
# place permanently -- this command just updates the same account each
# deploy rather than erroring if it already exists.
if [ -n "$ADMIN_USERNAME" ] && [ -n "$ADMIN_PASSWORD" ]; then
    python manage.py create_admin_login "$ADMIN_USERNAME" --password "$ADMIN_PASSWORD"
fi

# Optional: seed one outlet login the same way, if you set these too.
# For additional outlets, use the Django admin panel instead (see README) --
# it's fully web-based and needs no shell access.
if [ -n "$OUTLET_USERNAME" ] && [ -n "$OUTLET_DISPLAY_NAME" ] && [ -n "$OUTLET_PASSWORD" ]; then
    python manage.py create_outlet_login "$OUTLET_USERNAME" "$OUTLET_DISPLAY_NAME" --password "$OUTLET_PASSWORD"
fi
