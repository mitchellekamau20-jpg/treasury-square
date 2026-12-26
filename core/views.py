import logging
import smtplib
from urllib.parse import urlencode

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render

from blog.models import Post
from services.models import Service

from .forms import FAQMessageForm

logger = logging.getLogger(__name__)


class EmailDraftRedirect(HttpResponseRedirect):
    allowed_schemes = ["http", "https", "ftp", "mailto"]


def home(request):
    featured_services = Service.objects.filter(is_active=True, is_featured=True)[:3]
    latest_posts = Post.objects.filter(is_published=True).order_by("-published_at")[:3]
    return render(
        request,
        "core/home.html",
        {"featured_services": featured_services, "latest_posts": latest_posts},
    )


def about(request):
    return render(request, "core/about.html")


def faq(request):
    form = FAQMessageForm(request.POST or None)
    context = {
        "form": form,
        "contact_email": settings.CONTACT_EMAIL,
        "whatsapp_number": settings.WHATSAPP_NUMBER,
    }

    if request.method == "POST" and form.is_valid():
        message = (
            f"Name: {form.cleaned_data['name']}\n"
            f"Email: {form.cleaned_data['email']}\n\n"
            f"{form.cleaned_data['message']}"
        )
        if request.POST.get("delivery") == "whatsapp":
            return redirect(
                f"https://wa.me/{settings.WHATSAPP_NUMBER}?{urlencode({'text': message})}"
            )
        subject = f"Website enquiry from {form.cleaned_data['name']}"
        if (
            settings.EMAIL_BACKEND == "django.core.mail.backends.smtp.EmailBackend"
            and not settings.EMAIL_HOST_PASSWORD
        ):
            return EmailDraftRedirect(
                f"mailto:{settings.CONTACT_EMAIL}?"
                f"{urlencode({'subject': subject, 'body': message})}"
            )

        try:
            email = EmailMessage(
                subject=subject,
                body=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.CONTACT_EMAIL],
                reply_to=[form.cleaned_data["email"]],
            )
            sent_count = email.send(fail_silently=False)
            if sent_count != 1:
                raise smtplib.SMTPException("The email backend sent no messages.")
        except (OSError, smtplib.SMTPException):
            logger.exception("Unable to send FAQ enquiry email.")
            messages.error(
                request,
                "We couldn't send your email right now. Please try again or "
                "use the email link below.",
            )
            return render(request, "core/faq.html", context)

        messages.success(
            request,
            f"Your message has been sent to {settings.CONTACT_EMAIL}.",
        )
        return redirect("core:faq")

    return render(request, "core/faq.html", context)


def tools(request):
    return render(request, "core/tools.html")
