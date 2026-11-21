# Khu Portfolio

A server-rendered portfolio for Floriean N. Khu, built with Django 5.0.4 and SQLite.

## Run locally

Use Python 3.10 or newer (3.12 recommended).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Portfolio pages are available at `/`, `/about/`,
`/skills/`, `/projects/`, and `/contact/`. Contact messages are validated and
saved to the local SQLite database. View them in Django admin after creating a
local admin user with `python manage.py createsuperuser`.

## Tests

Run `python manage.py test portfolio.tests` to test page routes, contact
validation, and local message persistence.

## Vercel visual preview

The selected Vercel setup is a static portfolio preview. Install the project
requirements, then run `python manage.py export_preview` to render pages into
`vercel-preview/`. Deploy this repository to Vercel as a static project; the
included `vercel.json` uses that directory as its output.

The static preview does not process contact submissions. SQLite is local-only;
contact writes must not be expected to persist on Vercel. `khu-portfolio` is
the intended project slug only; ownership and availability are not implied.

Set a private `DJANGO_SECRET_KEY` and `DJANGO_ALLOWED_HOSTS` before exposing a
local Django deployment. No deployment or sign-in has been performed.
