# Maintenance Tracker

A simple internal tool for tracking outlet equipment: status, location, purchase records, and maintenance history — with photos.

Built with Django. Free to run and host (Render.com + Cloudinary).

## What it does

- Every item has: name, category, status (Working / Needs Attention / Under Repair / Retired), location within the outlet, assigned technician, warranty expiry, and notes.
- Each item has a **Purchase Log** (date, vendor, price, receipt photo) and a **Maintenance Log** (date, action taken, technician, next due date, photo) — add as many entries as you like over time.
- **Login model:** each outlet gets one shared login (e.g. `sunway_outlet`) and can only see/edit its own items. A separate **admin login** can see and manage every outlet.
- Uploaded photos are stored on Cloudinary (free tier) so they persist even though the free web hosting wipes its own disk on every restart.

## 1. Run it locally first (recommended before deploying)

```bash
cd maintracker
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # then edit .env if you want (optional locally)

python manage.py migrate

# create your outlets + logins
python manage.py create_admin_login owner --password "ChangeMe123!"
python manage.py create_outlet_login sunway_outlet "Sunway Outlet" --password "ChangeMe123!"
python manage.py create_outlet_login klcc_outlet "KLCC Outlet" --password "ChangeMe123!"

python manage.py runserver
```

Visit http://127.0.0.1:8000 and log in with one of the accounts above.

Without Cloudinary credentials set, uploaded photos are just saved to a local `media/` folder — handy for trying things out locally. You only need Cloudinary once you deploy for real (see below), so uploads persist on the free host.

## 2. Managing outlets & logins

Two built-in commands, run any time (locally or on the deployed server):

```bash
# Create/reset an outlet's shared login
python manage.py create_outlet_login <username> "<Outlet Name>" --password "<password>"

# Create/reset an admin login (sees ALL outlets)
python manage.py create_admin_login <username> --password "<password>"
```

You can also manage everything (outlets, items, users, logs) through the built-in admin panel at `/admin/` once logged in as an admin account.

## 3. Deploying for free

### a) Create a free Cloudinary account (for photo storage)

1. Sign up free at https://cloudinary.com
2. From your Cloudinary dashboard, copy your **Cloud name**, **API Key**, and **API Secret**. You'll paste these into Render in the next step.

### b) Deploy to Render.com

1. Push this project to a GitHub repo (private is fine).
2. Sign up free at https://render.com and connect your GitHub account.
3. Click **New +** → **Blueprint**, and point it at your repo. Render will read `render.yaml` in this project and automatically create:
   - a free PostgreSQL database
   - a free web service running this app
4. Render will ask you to fill in three environment variables it can't guess (`CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`) — paste the values from step (a).
5. Click **Apply**. Render will build and deploy automatically (the `build.sh` script runs migrations for you).
6. Once it's live, open the Render **Shell** tab for your web service and run the same commands from step 2 above to create your admin and outlet logins on the live database.

Your app will be live at `https://<your-app-name>.onrender.com`.

**Note on the free tier:** Render's free web service "spins down" after 15 minutes of no traffic. The next visit after that wakes it back up, which takes roughly 30–50 seconds — normal and expected on the free plan, not a bug.

### c) Custom domain (optional)

Render's free tier supports adding your own domain name later, for free, from the service's Settings → Custom Domains tab if you'd like something nicer than `*.onrender.com`.

## Project structure

```
maintracker/
├── accounts/     # login/outlet-access model + admin & outlet login management commands
├── outlets/      # Outlet model
├── items/        # Item, PurchaseLog, MaintenanceLog models, views, templates
├── templates/    # shared base template + login page
├── requirements.txt
├── build.sh      # Render build/deploy script
├── render.yaml   # Render Blueprint (auto-provisions web service + database)
└── .env.example  # copy to .env for local config
```

## Extending it later

Ideas for later, not built yet: due-date email/reminder notifications (Render's free tier doesn't support scheduled tasks, so this would need a small always-on worker or an external free cron service like cron-job.org hitting a Django management command endpoint), CSV export, barcode/QR lookup per item, multi-photo galleries per log entry.
