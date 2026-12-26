from datetime import datetime, timezone

from django.db import migrations


ARTICLES = [
    {
        "category": "Business basics",
        "category_slug": "business-basics",
        "title": "A calmer month-end: a practical bookkeeping checklist",
        "slug": "month-end-bookkeeping-checklist",
        "excerpt": "A repeatable close helps you spot missing records earlier and make better-informed decisions.",
        "body": (
            "A good month-end routine does not need to be complicated. It needs to be consistent.\n\n"
            "Start by collecting sales invoices, supplier receipts and expense records in one "
            "place. Reconcile bank, card and mobile-money transactions against your records, "
            "and follow up on items you cannot yet explain.\n\n"
            "Review customer balances and supplier bills. Note upcoming payroll, tax and other "
            "filing responsibilities, then check due dates against current official guidance "
            "rather than relying on an old calendar.\n\n"
            "Finally, prepare a simple income-and-expense summary, record any questions for your "
            "accountant, and store a secure copy of the supporting documents.\n\n"
            "Need help putting the routine in place? Explore our "
            "Accounting & Bookkeeping service and tell us what your current process looks like."
        ),
        "published_at": datetime(2026, 8, 12, 9, 0, tzinfo=timezone.utc),
        "read_time": 4,
    },
    {
        "category": "Starting a business",
        "category_slug": "starting-a-business",
        "title": "Starting a company in Kenya: records to get in order",
        "slug": "starting-a-company-kenya-records",
        "excerpt": "A useful starting checklist for founders preparing to register and operate a company.",
        "body": (
            "Before you begin an application, align on the proposed company name, ownership, "
            "director details and the structure that suits the business. Keep identity and "
            "contact details accurate and consistent across your records.\n\n"
            "After registration, organise your company documents, track important filing dates, "
            "keep clear records of decisions, and maintain an up-to-date view of shareholding. "
            "The exact requirements depend on your circumstances and the current rules.\n\n"
            "Use official Kenyan government sources to verify forms, fees and filing procedures. "
            "For help with the process, see our Corporate Secretarial service or request a "
            "consultation to discuss your next steps."
        ),
        "published_at": datetime(2026, 7, 22, 9, 0, tzinfo=timezone.utc),
        "read_time": 3,
    },
    {
        "category": "Personal finance",
        "category_slug": "personal-finance",
        "title": "A thoughtful first step toward investing",
        "slug": "thoughtful-first-step-investing",
        "excerpt": "Clarify your goals and time horizon before comparing investment options.",
        "body": (
            "Before comparing a unit trust, SACCO, bond or listed investment, pause to clarify "
            "what the money is for and when you may need it.\n\n"
            "Think about whether you have accessible savings for unexpected expenses, how much "
            "fluctuation you could tolerate, and whether you understand the fees, terms and "
            "risks of the product. Confirm details directly with authorised providers and read "
            "the relevant product documents carefully.\n\n"
            "Returns are not guaranteed and past performance does not ensure future results. "
            "Our Investment Advisory service can help you structure questions for your own "
            "research. The right next step depends on your individual situation."
        ),
        "published_at": datetime(2026, 6, 17, 9, 0, tzinfo=timezone.utc),
        "read_time": 3,
    },
]


def create_resources(apps, schema_editor):
    Category = apps.get_model("blog", "Category")
    Post = apps.get_model("blog", "Post")
    for article in ARTICLES:
        category, _ = Category.objects.get_or_create(
            slug=article["category_slug"],
            defaults={"name": article["category"]},
        )
        Post.objects.get_or_create(
            slug=article["slug"],
            defaults={
                "title": article["title"],
                "category_id": category.pk,
                "excerpt": article["excerpt"],
                "body": article["body"],
                "published_at": article["published_at"],
                "is_published": True,
                "read_time": article["read_time"],
            },
        )


def remove_resources(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    Category = apps.get_model("blog", "Category")
    Post.objects.filter(slug__in=[article["slug"] for article in ARTICLES]).delete()
    Category.objects.filter(
        slug__in=[article["category_slug"] for article in ARTICLES]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("blog", "0001_initial")]
    operations = [migrations.RunPython(create_resources, remove_resources)]
