import getpass
import os
import subprocess
import sys
import webbrowser
from threading import Timer
from pathlib import Path

import django
import psycopg


def run(*args):
    subprocess.run([sys.executable, "manage.py", *args], check=True)


def seed():
    from django.contrib.auth.models import User
    from django.test import Client
    from django.urls import reverse
    from tickets.models import Category, Ticket

    admin = User.objects.filter(is_superuser=True, is_active=True).first()
    if not admin:
        run("createsuperuser")
        admin = User.objects.get(is_superuser=True)
    if Ticket.objects.exists() or Category.objects.exists() or User.objects.filter(
        username__in=["student1", "staff1"]
    ).exists():
        print("Existing records found. Skipping demo data.")
        return

    # Submit the built-in admin forms locally so Django records each addition.
    client = Client(HTTP_HOST="localhost")
    client.force_login(admin)

    def add(model, **data):
        response = client.post(reverse(f"admin:{model}_add"), {**data, "_save": "Save"})
        if response.status_code != 302:
            raise RuntimeError(f"Check the admin form for {model}: {response.status_code}")

    for username in ["staff1", "student1"]:
        add("auth_user", username=username, usable_password="true",
            password1="Lab!Desk8426", password2="Lab!Desk8426")
    for name in ["Network", "Hardware"]:
        add("tickets_category", name=name)
    for title, description, priority, category, reporter in [
        ("Slow Wi-Fi in library", "Pages time out on the second floor.", "Medium", "Network", "student1"),
        ("Missing mouse in Lab 2", "PC 08 needs a replacement mouse.", "Low", "Hardware", "student1"),
        ("Projector offline in A12", "No HDMI signal during lectures.", "High", "Hardware", "staff1"),
    ]:
        add("tickets_ticket", title=title, description=description, priority=priority,
            category=Category.objects.get(name=category).pk, reporter=User.objects.get(username=reporter).pk)


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "helpdesk_project.settings")
    if "PGPASSWORD" not in os.environ:
        os.environ["PGPASSWORD"] = getpass.getpass("PostgreSQL password: ")
    with psycopg.connect(host="127.0.0.1", user=os.getenv("PGUSER", "postgres"),
                         dbname="postgres", autocommit=True) as connection:
        if not connection.execute("SELECT 1 FROM pg_database WHERE datname='campusfix'").fetchone():
            connection.execute("CREATE DATABASE campusfix")
    django.setup()
    run("migrate")
    seed()
    if "--setup-only" not in sys.argv:
        Timer(2, webbrowser.open, args=["http://127.0.0.1:8000/"]).start()
        run("runserver", "--noreload")
