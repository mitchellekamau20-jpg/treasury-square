from urllib.parse import parse_qs, urlsplit

import smtplib
from unittest.mock import patch

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape

from blog.models import Post
from consultations.models import Consultation
from services.models import Service


class PublicPagesTests(TestCase):
    def test_homepage_shows_seeded_services_and_resources(self):
        response = self.client.get(reverse("core:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Accounting &amp; Bookkeeping")
        self.assertContains(response, "Investment Advisory")
        self.assertContains(response, "Nairobi")
        self.assertTrue(response.context["featured_services"])
        self.assertTrue(response.context["latest_posts"])

    def test_service_pages_are_available(self):
        response = self.client.get(reverse("services:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Corporate Secretarial")

        for service in Service.objects.all():
            with self.subTest(service=service.slug):
                detail = self.client.get(service.get_absolute_url())
                self.assertEqual(detail.status_code, 200)
                self.assertContains(detail, escape(service.title))

    def test_resource_pages_are_available(self):
        response = self.client.get(reverse("blog:list"))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["posts"])

        post = Post.objects.filter(is_published=True).first()
        detail = self.client.get(post.get_absolute_url())
        self.assertEqual(detail.status_code, 200)
        self.assertContains(detail, post.title)

    def test_about_faq_and_calculator_pages_are_available(self):
        for page in ("core:about", "core:faq", "core:tools"):
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

        tools = self.client.get(reverse("core:tools"))
        for calculator in ("paye", "vat", "loan", "growth"):
            self.assertContains(tools, f'data-calculator="{calculator}"')

    def test_faq_whatsapp_submission_redirects_to_prefilled_chat(self):
        response = self.client.post(
            reverse("core:faq"),
            {
                "name": "Amina Client",
                "email": "amina@example.com",
                "message": "I have a question about bookkeeping.",
                "delivery": "whatsapp",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].startswith("https://wa.me/254723888351?"))
        message = parse_qs(urlsplit(response["Location"]).query)["text"][0]
        self.assertIn("I have a question about bookkeeping.", message)
        self.assertIn("amina@example.com", message)

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend",
        EMAIL_HOST_PASSWORD="",
    )
    def test_faq_email_without_smtp_password_opens_prefilled_email_draft(self):
        response = self.client.post(
            reverse("core:faq"),
            {
                "name": "Amina Client",
                "email": "amina@example.com",
                "message": "I have a question about bookkeeping.",
                "delivery": "email",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            response["Location"].startswith("mailto:treasuryconsultants@gmail.com?")
        )
        query = parse_qs(urlsplit(response["Location"]).query)
        self.assertEqual(query["subject"], ["Website enquiry from Amina Client"])
        self.assertIn("I have a question about bookkeeping.", query["body"][0])
        self.assertIn("amina@example.com", query["body"][0])

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        DEFAULT_FROM_EMAIL="treasuryconsultants@gmail.com",
    )
    def test_faq_email_submission_sends_to_company_and_confirms(self):
        response = self.client.post(
            reverse("core:faq"),
            {
                "name": "Amina Client",
                "email": "amina@example.com",
                "message": "I have a question about bookkeeping.",
                "delivery": "email",
            },
            follow=True,
        )

        self.assertEqual(
            response.redirect_chain,
            [(reverse("core:faq"), 302)],
        )
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["treasuryconsultants@gmail.com"])
        self.assertIn("I have a question about bookkeeping.", mail.outbox[0].body)
        self.assertEqual(mail.outbox[0].reply_to, ["amina@example.com"])
        self.assertContains(response, "Your message has been sent")

    @patch(
        "core.views.EmailMessage.send",
        side_effect=smtplib.SMTPException("SMTP unavailable"),
    )
    @override_settings(EMAIL_HOST_PASSWORD="configured-password")
    def test_faq_email_failure_is_reported_without_false_success(self, send_mock):
        with self.assertLogs("core.views", level="ERROR"):
            response = self.client.post(
                reverse("core:faq"),
                {
                    "name": "Amina Client",
                    "email": "amina@example.com",
                    "message": "I have a question about bookkeeping.",
                    "delivery": "email",
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "We couldn&#x27;t send your email right now")
        self.assertNotContains(response, "Your message has been sent")
        send_mock.assert_called_once()

    def test_faq_displays_company_email_and_whatsapp_number(self):
        response = self.client.get(reverse("core:faq"))

        self.assertContains(response, "treasuryconsultants@gmail.com")
        self.assertContains(response, "254723888351")
        self.assertContains(response, 'href="https://wa.me/254723888351"')

    def test_faq_message_form_rejects_invalid_email(self):
        response = self.client.post(
            reverse("core:faq"),
            {
                "name": "Amina Client",
                "email": "not-an-email",
                "message": "I have a question.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertNotIn("email_link", response.context)
        self.assertNotIn("whatsapp_link", response.context)


class ConsultationFormTests(TestCase):
    def test_valid_consultation_request_is_saved(self):
        response = self.client.post(
            reverse("consultations:book"),
            {
                "name": "Amina Client",
                "email": "amina@example.com",
                "phone": "+254700123456",
                "service": "Accounting & Bookkeeping",
                "preferred_date": "",
                "message": "I would like to discuss monthly bookkeeping.",
            },
        )

        self.assertRedirects(response, reverse("consultations:book"))
        self.assertEqual(Consultation.objects.count(), 1)
        consultation = Consultation.objects.get()
        self.assertEqual(consultation.email, "amina@example.com")
        self.assertEqual(consultation.status, "new")

    def test_invalid_consultation_request_is_not_saved(self):
        response = self.client.post(
            reverse("consultations:book"),
            {
                "name": "Amina Client",
                "email": "not-an-email",
                "phone": "+254700123456",
                "service": "Accounting & Bookkeeping",
                "preferred_date": "",
                "message": "I would like to discuss monthly bookkeeping.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertEqual(Consultation.objects.count(), 0)
