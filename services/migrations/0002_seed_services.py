from django.db import migrations


SERVICES = [
    {
        "title": "Accounting & Bookkeeping",
        "slug": "accounting-bookkeeping",
        "category": "accounting",
        "summary": "Reliable books, practical reporting and room to focus on running your business.",
        "description": (
            "Keep your financial records organised and your decisions grounded in current numbers.\n\n"
            "Our accounting and bookkeeping support can include monthly bookkeeping, payroll "
            "administration, KRA filing support, reconciliations, management accounts and audit "
            "preparation. We agree the right scope with you before work begins.\n\n"
            "Services are tailored to your business and records. Tax obligations and deadlines "
            "should always be confirmed against current Kenya Revenue Authority guidance."
        ),
        "icon": "bi-calculator",
        "is_featured": True,
        "display_order": 1,
    },
    {
        "title": "Investment Advisory",
        "slug": "investment-advisory",
        "category": "investment",
        "summary": "Understand your options and make informed decisions at your own pace.",
        "description": (
            "We help you make sense of investment choices through clear conversations about "
            "your goals, time horizon and risk tolerance.\n\n"
            "Discussions can cover unit trusts, SACCOs, bonds and the Nairobi Securities "
            "Exchange. Recommendations, where applicable, depend on your circumstances and "
            "should be considered alongside independently verified product information.\n\n"
            "Investment values can rise and fall. This website is for general information, not "
            "personal investment advice or a guarantee of returns."
        ),
        "icon": "bi-graph-up-arrow",
        "is_featured": True,
        "display_order": 2,
    },
    {
        "title": "Corporate Secretarial",
        "slug": "corporate-secretarial",
        "category": "secretarial",
        "summary": "Practical support for setting up and keeping your company records in order.",
        "description": (
            "Stay on top of the paperwork that keeps a company organised and its records up to date.\n\n"
            "Support can include company registration, annual returns, board resolutions, CR12 "
            "requests and share transfers. We help you understand the steps and prepare the "
            "appropriate documentation for your situation.\n\n"
            "Requirements may change and vary by company. We confirm current filing requirements "
            "with you before proceeding."
        ),
        "icon": "bi-buildings",
        "is_featured": True,
        "display_order": 3,
    },
]


def create_services(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    for service in SERVICES:
        Service.objects.get_or_create(slug=service["slug"], defaults=service)


def remove_services(apps, schema_editor):
    Service = apps.get_model("services", "Service")
    Service.objects.filter(
        slug__in=[service["slug"] for service in SERVICES]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("services", "0001_initial")]
    operations = [migrations.RunPython(create_services, remove_services)]
