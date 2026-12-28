from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Service


@login_required
def service_list(request):
    items = Service.objects.filter(is_active=True)
    return render(request, "services/list.html", {"services": items})


@login_required
def service_detail(request, slug):
    item = get_object_or_404(Service, slug=slug, is_active=True)
    related = Service.objects.filter(is_active=True).exclude(pk=item.pk)[:2]
    return render(
        request,
        "services/detail.html",
        {"service": item, "related_services": related},
    )
