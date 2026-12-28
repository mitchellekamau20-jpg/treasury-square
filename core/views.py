from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from blog.models import Post
from services.models import Service

from .email import EmailDeliveryError, EmailNotConfiguredError, send_company_email
from .forms import FAQMessageForm, SignupForm


def home(request):
    featured_services = Service.objects.filter(is_active=True, is_featured=True)[:3]
    latest_posts = Post.objects.filter(is_published=True).order_by("-published_at")[:3]
    return render(
        request,
        "core/home.html",
        {"featured_services": featured_services, "latest_posts": latest_posts},
    )


@login_required
def about(request):
    return render(request, "core/about.html")


@login_required
def faq(request):
    form = FAQMessageForm(request.POST or None)
    context = {
        "form": form,
        "contact_email": settings.COMPANY_EMAIL,
    }

    if request.method == "POST" and form.is_valid():
        message = (
            f"Name: {form.cleaned_data['name']}\n"
            f"Email: {form.cleaned_data['email']}\n\n"
            f"{form.cleaned_data['message']}"
        )
        try:
            send_company_email(
                subject=f"Website enquiry from {form.cleaned_data['name']}",
                body=message,
                reply_to=form.cleaned_data["email"],
            )
        except EmailNotConfiguredError:
            messages.error(
                request,
                "Email delivery is not configured. Please contact us using the "
                "email link below.",
            )
            return render(request, "core/faq.html", context)
        except EmailDeliveryError:
            messages.error(
                request,
                "We couldn't send your email right now. Please try again or "
                "use the email link below.",
            )
            return render(request, "core/faq.html", context)

        messages.success(
            request,
            f"Your message has been sent to {settings.COMPANY_EMAIL}.",
        )
        return redirect("core:faq")

    return render(request, "core/faq.html", context)


@login_required
def tools(request):
    return render(request, "core/tools.html")


def signup(request):
    if request.user.is_authenticated:
        return redirect("core:home")

    form = SignupForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Your account has been created.")
        return redirect("core:home")

    return render(request, "registration/signup.html", {"form": form})
