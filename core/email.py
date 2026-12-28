import logging
import smtplib

from django.conf import settings
from django.core.mail import EmailMessage

logger = logging.getLogger(__name__)


class EmailNotConfiguredError(Exception):
    pass


class EmailDeliveryError(Exception):
    pass


def send_company_email(subject, body, reply_to=None):
    if (
        settings.EMAIL_BACKEND == "django.core.mail.backends.smtp.EmailBackend"
        and (not settings.EMAIL_HOST_USER or not settings.EMAIL_HOST_PASSWORD)
    ):
        logger.error("Company email delivery is missing SMTP credentials.")
        raise EmailNotConfiguredError

    try:
        email = EmailMessage(
            subject=subject,
            body=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.COMPANY_EMAIL],
            reply_to=[reply_to] if reply_to else [],
        )
        sent_count = email.send(fail_silently=False)
        if sent_count != 1:
            raise smtplib.SMTPException("The email backend sent no messages.")
    except (OSError, smtplib.SMTPException) as exc:
        logger.exception("Unable to send company email.")
        raise EmailDeliveryError from exc
