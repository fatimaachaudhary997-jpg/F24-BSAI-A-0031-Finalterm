from django.contrib.auth.models import User
from django.db.models import ProtectedError
from django.test import TestCase
from .models import Category, Ticket


class DeskTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user("student1")
        self.other = User.objects.create_user("staff1")
        self.category = Category.objects.create(name="Network")
        self.data = dict(title="Slow internet", description="Library", priority="High",
                         category=self.category.pk, reporter=self.other.pk)
        self.client.force_login(self.owner)

    def test_access(self):
        self.client.logout()
        for path in ["/", "/tickets/new/", "/tickets/1/", "/tickets/1/edit/"]:
            self.assertRedirects(self.client.get(path), "/accounts/login/?next=" + path)

    def test_create_edit(self):
        self.assertContains(self.client.get("/"), "No tickets yet.")
        response = self.client.post("/tickets/new/", dict(self.data, title=" abc "))
        self.assertContains(response, "at least 5")
        response = self.client.post("/tickets/new/", self.data)
        ticket = Ticket.objects.get()
        self.assertRedirects(response, ticket.get_absolute_url())
        self.assertEqual(ticket.reporter, self.owner)
        url = ticket.get_absolute_url() + "edit/"
        self.assertContains(self.client.get(ticket.get_absolute_url()), url)
        self.client.post(url, dict(self.data, title="Updated issue"))
        ticket.refresh_from_db()
        self.assertEqual(ticket.title, "Updated issue")
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(ticket.get_absolute_url()), url)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.assertEqual(self.client.post(url, self.data).status_code, 403)

    def test_relations_and_order(self):
        for title in ["First", "Second"]:
            Ticket.objects.create(title=title, category=self.category, reporter=self.owner)
        self.assertEqual(Ticket.objects.first().priority, "Medium")
        self.assertEqual(self.client.get("/").context["ticket_list"][0].title, "Second")
        with self.assertRaises(ProtectedError):
            self.category.delete()
        self.owner.delete()
        self.assertFalse(Ticket.objects.exists())
