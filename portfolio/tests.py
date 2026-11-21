from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioRouteTests(TestCase):
    def test_all_portfolio_pages_render(self):
        for name in ("home", "about", "skills", "projects", "contact"):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_about_contains_approved_biography_and_hobbies(self):
        response = self.client.get(reverse("about"))
        self.assertContains(response, "Palawan State University – Rizal Campus")
        self.assertContains(response, "Listening to Music")
        self.assertContains(response, "Playing Badminton")

    def test_projects_contains_only_the_two_reference_screenshots(self):
        response = self.client.get(reverse("projects"))
        self.assertContains(response, "scholarhub-homepage.png")
        self.assertContains(response, "scholarhub-sign-in.png")
        self.assertContains(response, "https://psuscholarhub.netlify.app/")


class ContactFormTests(TestCase):
    def test_invalid_email_is_rejected_without_saving(self):
        response = self.client.post(
            reverse("contact"),
            {"name": "Ada Example", "email": "not-an-email", "message": "A valid length message."},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_short_message_is_rejected_without_saving(self):
        response = self.client.post(
            reverse("contact"),
            {"name": "Ada Example", "email": "ada@example.com", "message": "Short"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please write at least 10 characters.")
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_valid_submission_is_persisted_and_redirected(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "  Ada Example  ",
                "email": "ada@example.com",
                "message": "  Hello, I would love to connect.  ",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("contact"))
        saved = ContactMessage.objects.get()
        self.assertEqual(saved.name, "Ada Example")
        self.assertEqual(saved.email, "ada@example.com")
        self.assertEqual(saved.message, "Hello, I would love to connect.")
        self.assertContains(response, "Your message has been saved on this local app.")
