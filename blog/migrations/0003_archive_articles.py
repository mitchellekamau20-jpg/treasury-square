from datetime import datetime, timedelta, timezone

from django.db import migrations


NAIROBI_TZ = timezone(timedelta(hours=3))

ARTICLES = [
    {
        "category": "Personal finance",
        "category_slug": "personal-finance",
        "title": "The Three Ways to Wealth",
        "slug": "the-three-ways-to-wealth",
        "excerpt": "A reflection on building wealth through enterprise, employment, saving and investing.",
        "body": (
            "There are only three ways to wealth.\n\n"
            "1. Creative enterprise\n"
            "The rule is simple: find a product or service you can sell. Make sure the "
            "difference between the cost and sale price is wide enough to leave a margin. "
            "Attract customers through advertising so that even if the margin is small, "
            "you can still make a good profit.\n\n"
            "2. Employment\n"
            "Contrary to the popular belief that employment cannot make you wealthy, I "
            "would say that it can. The trick is how much of your salary you save. If you "
            "earn 100,000 a month and spend 105,000 in the same month, you are living "
            "beyond your means. If, on the other hand, you earn 50,000 a month and spend "
            "20,000 on all your expenses, you are in a stronger position than someone "
            "who earns 100,000 and spends more than they earn.\n\n"
            "3. Savings and investment\n"
            "If you engage in creative enterprise or employment and do not save or invest "
            "the profits elsewhere, eventually they may be consumed and you can end up "
            "back at square one. Consider high-yield instruments, accounts with "
            "withdrawal restrictions, long-term stocks and bonds, and partnerships in "
            "small companies with growth prospects. Consider how to protect savings and "
            "investments from loss, including through capital-protection agreements and "
            "instruments.\n\n"
            "As far as I am concerned, I do not know of another way to gain wealth that "
            "does not originate from these three. Keep the interaction going by following "
            "the site, commenting and subscribing for alerts on new articles.\n\n"
            "Original illustrations: entrepreneurship "
            "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgXn-WyxWpdQ8rYAaisyG1PamUT_8Xx_yzyH352B1BPrA20KHp8dg66GCVvfVRJAxJbV5XZKZKKRoboIdjZjKotPcM807I2sNxFIzwxBxBolz4h1MchjqTKEMUEAfwtEu9uyRIv7DFrpDM/s400/entrepreneurship+image.jpg; "
            "employment "
            "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjS61pFx9ykH8gP-vBfYntabxipMrglefp95P5Q9JZTjM0dURYkLutDVBcrN56yj6eTKnQRZcIPdQ1y5SY00EBGcRKnUT1Va6AuYsTnomg16VWj5j9kSjDoA4UCZFZB_Fpxz5pDQYpjCRc/s400/employment+image.jpg; "
            "savings "
            "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiwRby3sASVni8YiM8g4q6X11ZfP8NKbU5MpUNYtGF7vH2TzBjf0SLlWMt-XoQagvFDn4h66SPMe2wxodUexNo-yGfMTtmQyJPUrSDTUVn6F10r4WUB4sEWi3QPCQf67Ges0TKErWUNn0o/s400/savings+image.jpg; "
            "investment "
            "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiiL4PhsbOXYH8YVeWfFzdp6o3xf7YtOWjjjFw707UuJqopgLyTb4ijN-QNvsv0ctwg7ZVR2o_u86jDGsO0XLcQZntZcmnxwTi5oZOhx5st31Ze3Ic4MDl1GbMWQ4UVf_V_RuF75U7_rKw/s400/investment+image.jpg.\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2020, 8, 26, 9, 14, tzinfo=NAIROBI_TZ),
        "read_time": 4,
    },
    {
        "category": "Insurance",
        "category_slug": "insurance",
        "title": "Life Insurance and the Five Groups of People Who Need It Most",
        "slug": "life-insurance-five-groups-who-need-it-most",
        "excerpt": "Five situations in which life insurance may help protect dependants and loved ones.",
        "body": (
            "Life insurance is an assurance that, even when things go south as they "
            "inevitably can, loved ones will not be left with the burden of taking care "
            "of everything. While it is important to consider life insurance, some groups "
            "may need it most because of their work, business commitments or health.\n\n"
            "1. People who have financial dependants\n"
            "You want to be sure that, in your absence, your dependants will still be "
            "supported by your insurance policy.\n\n"
            "2. People with joint financial obligations\n"
            "You do not want to leave others with the burden of transactions and "
            "agreements you entered into.\n\n"
            "3. People with financial plans in place for the benefit of others\n"
            "This may include education plans for your children. In your absence, you "
            "want to be sure the policy will ease pressure on your children and close "
            "family members.\n\n"
            "4. People predisposed to adverse health conditions\n"
            "The condition may be genetic or otherwise. While maintaining premiums "
            "during health complications can be difficult, it may be prudent to maintain "
            "the policy.\n\n"
            "5. People whose jobs can be considered dangerous\n"
            "This includes, but is not limited to, security officers, firefighters and "
            "machine operators.\n\n"
            "Once again, insurance is assurance that, even in the worst circumstances, "
            "you and your loved ones can still carry on.\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2020, 6, 14, 11, 1, tzinfo=NAIROBI_TZ),
        "read_time": 3,
    },
    {
        "category": "Capital markets",
        "category_slug": "capital-markets",
        "title": "Statute Law (Miscellaneous Amendments) Act No. 12 of 2019: Is This the Fall of Investor Protection?",
        "slug": "statute-law-amendments-2019-investor-protection",
        "excerpt": "A 2019 commentary on proposed changes to takeover thresholds and their implications for investor protection in Kenya.",
        "body": (
            "The main reason companies exist is to increase shareholder wealth. Whether "
            "private or public, the essence of business is growth. If someone wants to "
            "divest from a business or diversify their interests, it should be by free "
            "will. That is why the law places a high threshold on hostile takeovers.\n\n"
            "That may no longer be the case if the recent change in law is anything to "
            "go by. If, by good luck or sheer financial muscle, I manage to acquire a "
            "50% shareholding in Safaricom PLC, I would be protected by the law to "
            "acquire the rest of the shareholding if I so wish. In progressive societies "
            "(Kenya included), the move is toward consumer, investor, minority, deposits "
            "and pension-fund protection.\n\n"
            "This change of law therefore erodes gains made in the sector and thrusts "
            "the market into a cannibal market—the law of the jungle—where investors "
            "may be at the mercy of majority shareholders. The exposure is so raw that "
            "shareholders can combine to reach the 50% legal threshold and make a "
            "hostile takeover. That must not be allowed to happen. If it does, the "
            "relevance of both the CMA and NSE will be put in serious doubt.\n\n"
            "At face value, the change appears small, perhaps intended to make "
            "takeovers of target companies easier. However, the reactions that follow "
            "may leave the market unprepared. I am talking about insider dealings, "
            "deliberate overvaluations and conflicts of interest as interested parties "
            "try to outdo each other in acquiring majority shareholdings. That will "
            "not be good for the market or the country.\n\n"
            "Do not be shocked if, in the near future, you hear of an extraordinary "
            "general meeting being called by directors in a company where you own "
            "shares. Agenda item one may be the takeover of your shares by the majority. "
            "They may console you by buying your shares at a premium, and that will be "
            "all. Champions of industry need to challenge this tendency. Investors "
            "must speak up. We hope the regulator will play by fair, progressive rules, "
            "recognising Kenya as a destination for both local and foreign investment.\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2019, 10, 29, 10, 38, tzinfo=NAIROBI_TZ),
        "read_time": 5,
    },
    {
        "category": "Careers",
        "category_slug": "careers",
        "title": "Sharing Is Caring: Senior Accountant Needed",
        "slug": "senior-accountant-job-privatization-commission",
        "excerpt": "A shared Senior Accountant job notice for the Privatization Commission.",
        "body": (
            "Senior Accountant position at the Privatization Commission:\n"
            "https://www.careerpointkenya.co.ke/job/senior-accountant-job-privatization-commission/\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2019, 9, 24, 10, 18, tzinfo=NAIROBI_TZ),
        "read_time": 1,
    },
    {
        "category": "Careers",
        "category_slug": "careers",
        "title": "Working in an NGO Is Still Cool",
        "slug": "working-in-an-ngo-is-still-cool",
        "excerpt": "A personal reflection on the rewards and trade-offs of working for an NGO.",
        "body": (
            "Mention work in an NGO and everyone will say, “I want to be the one.” "
            "While pay at well-established NGOs can be pretty good, the work also "
            "comes with issues here and there. Sometimes you are required to work long "
            "hours or far away from your current residence. That can put you in a "
            "difficult position as you try to balance work and family, work and friends, "
            "and everything else.\n\n"
            "At the end of it all, an NGO job is still worth the effort. You can try "
            "this Finance and Administrative Assistant opportunity at Heifer "
            "International:\n"
            "https://www.careerpointkenya.co.ke/job/finance-administrative-assistant-job-heifer-international/?utm_source=the-star.co.ke\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2019, 9, 17, 10, 11, tzinfo=NAIROBI_TZ),
        "read_time": 2,
    },
    {
        "category": "Public finance",
        "category_slug": "public-finance",
        "title": "County Governments: The Beautiful Aspect",
        "slug": "county-governments-the-beautiful-aspect",
        "excerpt": "Public access to county financial statements can help people review and question how funds are managed.",
        "body": (
            "One great advantage of county government operations is the way they "
            "present their financial statements. Members of the public can go through "
            "the reports and raise questions about issues they are not comfortable "
            "with. Here is a snippet from Makueni County:\n"
            "https://makueni.go.ke/reports/financial-reports/quarterly-reports-and-financial-statements-q4-fy-2018-19/\n\n"
            "Originally posted by Paul Ephans."
        ),
        "published_at": datetime(2019, 9, 17, 9, 41, tzinfo=NAIROBI_TZ),
        "read_time": 1,
    },
]


def create_archive_articles(apps, schema_editor):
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


def remove_archive_articles(apps, schema_editor):
    Post = apps.get_model("blog", "Post")
    Post.objects.filter(slug__in=[article["slug"] for article in ARTICLES]).delete()


class Migration(migrations.Migration):
    dependencies = [("blog", "0002_seed_resources")]

    operations = [
        migrations.RunPython(create_archive_articles, remove_archive_articles),
    ]
