import logging

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from core.email import (
    EmailDeliveryError,
    EmailNotConfiguredError,
    send_company_email,
)
from .forms import ConsultationForm

logger = logging.getLogger(__name__)


@login_required
def book(request):
    if request.method == "POST":
        form = ConsultationForm(request.POST)
        if form.is_valid():
            consultation = form.save()
            body = (
                f"Name: {consultation.name}\n"
                f"Email: {consultation.email}\n"
                f"Phone: {consultation.phone}\n"
                f"Service: {consultation.service}\n"
                f"Preferred date: {consultation.preferred_date or 'Not specified'}\n\n"
                f"Message:\n{consultation.message}"
            )
            try:
                send_company_email(
                    subject="New website consultation request",
                    body=body,
                    reply_to=consultation.email,
                )
            except (EmailNotConfiguredError, EmailDeliveryError):
                logger.warning(
                    "Consultation request %s was saved but could not be emailed.",
                    consultation.pk,
                )
                messages.error(
                    request,
                    "Your request was saved, but we couldn't notify the company "
                    f"by email. Please contact {settings.COMPANY_EMAIL}.",
                )
                return redirect("consultations:book")

            messages.success(
                request,
                "Thank you. Your consultation request was sent to "
                f"{settings.COMPANY_EMAIL}, and our team will be in touch.",
            )
            return redirect("consultations:book")
    else:
        form = ConsultationForm()
    return render(request, "consultations/book.html", {"form": form})
