import smtplib
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.html import escape

from blog.models import Post
from consultations.models import Consultation
from services.models import Service


class PublicPagesTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(username="page-test")
        self.client.force_login(user)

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

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend",
        EMAIL_HOST_USER="faq@treasuryfinance.co.ke",
        EMAIL_HOST_PASSWORD="",
    )
    @patch("core.email.EmailMessage.send")
    def test_faq_email_without_smtp_password_reports_configuration_error(
        self, send_mock
    ):
        with self.assertLogs("core.email", level="ERROR"):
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
        self.assertContains(response, "Email delivery is not configured.")
        self.assertNotContains(response, "Your message has been sent")
        send_mock.assert_not_called()

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        DEFAULT_FROM_EMAIL="faq@treasuryfinance.co.ke",
        COMPANY_EMAIL="faq@treasuryfinance.co.ke",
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
        self.assertEqual(mail.outbox[0].to, ["faq@treasuryfinance.co.ke"])
        self.assertIn("I have a question about bookkeeping.", mail.outbox[0].body)
        self.assertEqual(mail.outbox[0].reply_to, ["amina@example.com"])
        self.assertContains(response, "Your message has been sent to faq@treasuryfinance.co.ke.")

    @patch(
        "core.email.EmailMessage.send",
        side_effect=smtplib.SMTPException("SMTP unavailable"),
    )
    @override_settings(EMAIL_HOST_PASSWORD="configured-password")
    def test_faq_email_failure_is_reported_without_false_success(self, send_mock):
        with self.assertLogs("core.email", level="ERROR"):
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

    @override_settings(COMPANY_EMAIL="faq@treasuryfinance.co.ke")
    def test_faq_displays_company_email_without_sms_option(self):
        response = self.client.get(reverse("core:faq"))

        self.assertContains(response, "faq@treasuryfinance.co.ke")
        self.assertNotContains(response, "Send by SMS")
        self.assertNotContains(response, "Africa's Talking")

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
        self.assertNotIn("sms_link", response.context)


class AuthenticationTests(TestCase):
    def test_login_and_signup_pages_render(self):
        login_page = self.client.get(reverse("core:login"))
        signup_page = self.client.get(reverse("core:signup"))

        self.assertEqual(login_page.status_code, 200)
        self.assertContains(login_page, "Log in to your account.")
        self.assertEqual(signup_page.status_code, 200)
        self.assertContains(signup_page, "Create your account.")

    def test_signup_creates_user_and_starts_authenticated_session(self):
        response = self.client.post(
            reverse("core:signup"),
            {
                "username": "amina",
                "email": "amina@example.com",
                "password1": "T0ugh-password!2026",
                "password2": "T0ugh-password!2026",
            },
        )

        self.assertRedirects(response, reverse("core:home"))
        user = User.objects.get(username="amina")
        self.assertEqual(user.email, "amina@example.com")
        self.assertTrue(user.check_password("T0ugh-password!2026"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_signup_rejects_duplicate_email(self):
        User.objects.create_user(
            username="existing",
            email="amina@example.com",
            password="T0ugh-password!2026",
        )

        response = self.client.post(
            reverse("core:signup"),
            {
                "username": "new-user",
                "email": "AMINA@example.com",
                "password1": "T0ugh-password!2026",
                "password2": "T0ugh-password!2026",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with this email already exists.")
        self.assertEqual(User.objects.count(), 1)

    def test_login_and_logout_manage_session(self):
        user = User.objects.create_user(
            username="amina",
            password="T0ugh-password!2026",
        )

        response = self.client.post(
            reverse("core:login"),
            {"username": "amina", "password": "T0ugh-password!2026"},
        )
        self.assertRedirects(response, reverse("core:home"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

        response = self.client.post(reverse("core:logout"))
        self.assertRedirects(response, reverse("core:home"))
        self.assertNotIn("_auth_user_id", self.client.session)


class VisitorAccessTests(TestCase):
    def test_home_login_and_signup_are_public(self):
        for page in ("core:home", "core:login", "core:signup"):
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

        homepage = self.client.get(reverse("core:home"))
        self.assertNotContains(homepage, "dropdown-toggle")

    def test_every_other_site_section_redirects_anonymous_visitors(self):
        protected_pages = [
            reverse("core:about"),
            reverse("core:faq"),
            reverse("core:tools"),
            reverse("services:list"),
            reverse("services:detail", args=["accounting-bookkeeping"]),
            reverse("blog:list"),
            reverse("blog:detail", args=["not-public"]),
            reverse("consultations:book"),
        ]

        for page in protected_pages:
            with self.subTest(page=page):
                response = self.client.get(page)
                self.assertEqual(response.status_code, 302)
                self.assertEqual(urlsplit(response.url).path, reverse("core:login"))
                self.assertEqual(parse_qs(urlsplit(response.url).query)["next"], [page])

    def test_anonymous_consultation_post_is_not_saved(self):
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

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Consultation.objects.count(), 0)


class ConsultationFormTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(username="consultation-test")
        self.client.force_login(user)

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        DEFAULT_FROM_EMAIL="faq@treasuryfinance.co.ke",
        COMPANY_EMAIL="faq@treasuryfinance.co.ke",
    )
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
            follow=True,
        )

        self.assertRedirects(response, reverse("consultations:book"))
        self.assertEqual(Consultation.objects.count(), 1)
        consultation = Consultation.objects.get()
        self.assertEqual(consultation.email, "amina@example.com")
        self.assertEqual(consultation.status, "new")
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["faq@treasuryfinance.co.ke"])
        self.assertEqual(mail.outbox[0].reply_to, ["amina@example.com"])
        self.assertIn("I would like to discuss monthly bookkeeping.", mail.outbox[0].body)
        self.assertContains(
            response,
            "Your consultation request was sent to faq@treasuryfinance.co.ke",
        )

    @patch(
        "core.email.EmailMessage.send",
        side_effect=smtplib.SMTPException("SMTP unavailable"),
    )
    @override_settings(
        EMAIL_HOST_USER="faq@treasuryfinance.co.ke",
        EMAIL_HOST_PASSWORD="configured-password",
    )
    def test_consultation_is_saved_and_failure_is_reported_when_email_fails(
        self, send_mock
    ):
        with self.assertLogs("core.email", level="ERROR"):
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
                follow=True,
            )

        self.assertEqual(Consultation.objects.count(), 1)
        self.assertContains(response, "Your request was saved, but we couldn")
        self.assertNotContains(response, "Your consultation request was sent")
        send_mock.assert_called_once()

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
