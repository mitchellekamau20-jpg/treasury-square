from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ConsultationForm


def book(request):
    if request.method == "POST":
        form = ConsultationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you. Your consultation request is in, and our team will be in touch.",
            )
            return redirect("consultations:book")
    else:
        form = ConsultationForm()
    return render(request, "consultations/book.html", {"form": form})
