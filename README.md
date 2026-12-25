# Junaiden Alon — Developer Portfolio (Django)

Simple at madaling maintindihan na portfolio para kay **Junaiden Alon**, BSCS Graduate sa **University of Southern Mindanao (USM) — Kabacan**.

- ✅ Gumagana sa **Desktop, Laptop, at Android** (responsive design)
- ✅ **Custom-designed Admin panel** (dark/light theme, matching branding, quick actions) para mag-update ng profile at mga natapos na trabaho kahit anong taon
- ✅ **Password reset** (via email link o offline command kapag nakalimutan ang password)
- ✅ **SQLite** sa local dev, **PostgreSQL** kapag ine-render / i-deploy
- ✅ Walang komplikadong setup

---

## 1. Setup sa VS Code (Local)

Buksan ang folder na ito sa VS Code, then sa terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py reset_admin_password
python manage.py runserver
```

Kung mag-error ang `Activate.ps1`, gamitin: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` saka ulitin.

Buksan sa browser: **http://127.0.0.1:8000**

> `seed_demo` ay nagdadagdag ng 6 na **sample** projects (2022–2026) para makita agad ang itsura. Pwede mong i-edit o burahin lahat sa Admin pagkatapos.

### Admin account
Gumawa ng admin account sa pamamagitan ng:

```powershell
python manage.py reset_admin_password
```

Ilagay ang username (`admin` by default) at **sarili mong malakas na password**. Pwede rin ang `python manage.py createsuperuser`.

Ilagay ang totoo mong email sa admin user (**Admin → Users**) para gumana ang Forgot Password. Huwag ilagay ang password sa README o sa anumang naka-commit na file.

| Page | URL |
|---|---|
| Portfolio (public) | `http://127.0.0.1:8000/` |
| Admin panel | `http://127.0.0.1:8000/admin/` |
| Styled admin login | `http://127.0.0.1:8000/accounts/login/` |
| Forgot password | `http://127.0.0.1:8000/accounts/password-reset/` |

---

## 2. Paano mag-update ng natapos na trabaho

1. Mag-login sa `/admin/` (o `/accounts/login/`).
2. Sa **Projects / Works** → **Add project**:
   - **Title** — pangalan ng trabaho
   - **Slug** — auto-generate from title
   - **Summary** — maikling description sa card
   - **Details** — buong kwento (optional)
   - **Year** — taon ng pagtapos (hal. 2022, 2023, 2024, 2025, 2026)
   - **Category, Role, Tech** — comma-separated ang tech (hal. `Django, PostgreSQL, JavaScript`)
   - **Live demo URL / Source URL / Screenshot URL** — optional
   - **Featured** — i-check para may ★ highlight
3. I-save → agad na lalabas sa portfolio, naka-group ayon sa taon.
4. Sa **Profile**, i-edit ang email, links, about, at availability (iisang record lang ito).

---

## 3. Kapag nakalimutan ang password (3 paraan)

**A. Offline / pinakamabilis (walang email kailangan):**
```powershell
python manage.py reset_admin_password
```
Ita-type ang bagong password, then mag-login ulit sa `/admin/`.

Pwede rin direkta: `python manage.py reset_admin_password --new-password "BagongPass123!"`

**B. Forgot password sa browser (secure email link):**
- Pumunta sa `/accounts/password-reset/`, ilagay ang **email ng admin account**.
- **Sa local:** ang reset link ay **na-print ng buo sa isang linya sa terminal** — kopyahin at i-open sa browser (walang email setup na kailangan).
- **Sa deployed site:** magpadala ng tunay na email gamit ang SMTP settings sa `.env` (tingnan ang `.env.example`).

> ⚠️ Mahalaga: ilagay ang tama mong email sa **Admin → Profile** at sa **admin user** para gumana ang Forgot Password.

**C. Bagong admin user:**
```powershell
python manage.py createsuperuser
```

---

## 4. PostgreSQL kapag ine-render / i-deploy

Ang app ay **awtomatikong gumagamit ng SQLite sa local** at **PostgreSQL kapag may `DATABASE_URL` o `USE_POSTGRES=True`**. Walang kailangang i-edit na code.

### Option A: `DATABASE_URL` (pinakamadali sa Render, Railway, Fly, atbp.)
Itakda sa environment variables ng host:

```
DATABASE_URL=postgres://user:password@host:5432/dbname
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=<long-random-secret>
DJANGO_ALLOWED_HOSTS=your-app.onrender.com
USE_HTTPS=True
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

May kasamang `build.sh` at `Procfile` para sa **Render.com**:
1. Create **PostgreSQL** database sa Render → kopyahin ang **Internal Database URL**.
2. Create **Web Service** → connect sa repo → Environment: Python.
3. Idagdag ang env vars sa itaas (ang `DATABASE_URL` ay galing sa Postgres).
4. Build Command: `./build.sh` · Start Command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
5. Pagkatapos mag-deploy: `python manage.py createsuperuser` (o `reset_admin_password`) sa Render Shell para makagawa ng admin.

### Option B: Local PostgreSQL
Kopyahin ang `.env.example` bilang `.env`, then i-uncomment:

```
USE_POSTGRES=True
POSTGRES_DB=junaiden_portfolio
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

Tapos: `python manage.py migrate` at `python manage.py runserver`.

> 💡 Note: Sa ilang Windows PC, maaaring i-block ng system policy ang `psycopg[binary]` DLL para sa local Postgres. Sa Render (Linux) walang ganyang isyu — kaya pwede mong gamitin ang SQLite sa local at PostgreSQL sa deploy nang walang babagong code.

---

## 5. VS Code shortcuts

Sa **Terminal → Run Task**, may handa nang tasks:
- `Django: Run Server`
- `Django: Make Migrations`
- `Django: Migrate`
- `Django: Reset Admin Password`
- `Django: Seed Demo Data`

Pwede rin i-press ang **F5** para i-run ang server na may debugger (`launch.json`).

---

## 6. Structure ng files (madaling maintindihan)

```
config/          settings.py (database, email, login), urls.py
portfolio/       models.py (Profile + Project), admin.py, views.py
                 management/commands/reset_admin_password.py
                 management/commands/seed_demo.py
templates/       base.html, portfolio/, registration/, admin/login.html
static/          css/style.css, js/main.js
build.sh         Render build script
Procfile         Render start command
```

**Buod:** iisa lang ang data na ina-update mo — `Profile` at `Project`. Lahat ng design at filters awtomatikong nag-a-adjust sa phone, laptop, at desktop.
