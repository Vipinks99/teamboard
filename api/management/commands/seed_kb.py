from django.core.management.base import BaseCommand

from api.models import KBEntry

Category = KBEntry.Category

ENTRIES = [
    (
        Category.DATABASE,
        "What is select_related in Django ORM?",
        "select_related performs a SQL JOIN and fetches related ForeignKey and "
        "OneToOne objects in the same query. Knowing how to use select_related is "
        "the simplest fix for N+1 queries on single-valued relations.",
    ),
    (
        Category.DATABASE,
        "When should I use prefetch_related instead of select_related?",
        "Use prefetch_related for ManyToMany and reverse ForeignKey relations. It "
        "runs a second query and joins the rows in Python. If you already know how "
        "to use select_related, treat prefetch_related as its multi-valued partner.",
    ),
    (
        Category.DATABASE,
        "How does transaction.atomic() work?",
        "transaction.atomic() wraps a block in a database transaction. If the block "
        "raises an exception, every write inside it is rolled back.",
    ),
    (
        Category.DATABASE,
        "When should I use Q objects?",
        "Use Q objects when a Django ORM filter needs OR, NOT or nested conditions, "
        "for example Q(question__icontains=term) | Q(answer__icontains=term).",
    ),
    (
        Category.DATABASE,
        "What does a database index do?",
        "An index lets PostgreSQL find rows without scanning the whole table. It "
        "speeds up reads and adds a small cost to every write.",
    ),
    (
        Category.API,
        "What is a JWT token?",
        "A JWT is a signed token that carries claims such as the user id and expiry. "
        "The server verifies the signature, so it needs no session lookup.",
    ),
    (
        Category.API,
        "How does JWT authentication work in Django REST Framework?",
        "SimpleJWT reads the Authorization: Bearer header, verifies the token and "
        "sets request.user. Requests without a valid token receive a 401.",
    ),
    (
        Category.API,
        "What is the difference between 401 and 403?",
        "401 means the API could not authenticate the caller. 403 means the caller "
        "is known but does not have permission for the action.",
    ),
    (
        Category.API,
        "What is an API key?",
        "An API key is a credential issued by the server that identifies the calling "
        "application. Store it as a secret and never expose it in client code.",
    ),
    (
        Category.FRAMEWORK,
        "What are signals in Django?",
        "Django signals let code react to events such as post_save. Connect them in "
        "AppConfig.ready() so each receiver is registered once at startup.",
    ),
    (
        Category.FRAMEWORK,
        "How do custom permissions work in Django REST Framework?",
        "Extend BasePermission and override has_permission(). Returning False gives "
        "an authenticated caller a 403 response.",
    ),
    (
        Category.CLOUD,
        "What is the difference between a Docker image and a container?",
        "An image is a read-only template. A container is a running instance of that "
        "image with its own writable layer.",
    ),
    (
        Category.CLOUD,
        "How do I persist PostgreSQL data in Docker?",
        "Mount a named volume at the PostgreSQL data directory. The data then "
        "survives when the container is removed and recreated.",
    ),
    (
        Category.GENERAL,
        "Why should credentials live in environment variables?",
        "Environment variables keep secrets out of source control and let each "
        "deployment use its own values. A .env file is convenient for local work.",
    ),
]


class Command(BaseCommand):
    help = "Seed the knowledge base. Safe to run more than once."

    def handle(self, *args, **options):
        created_count = 0
        for category, question, answer in ENTRIES:
            _, created = KBEntry.objects.get_or_create(
                question=question,
                defaults={"answer": answer, "category": category},
            )
            created_count += created

        self.stdout.write(
            self.style.SUCCESS(
                f"Created {created_count} entries, "
                f"{len(ENTRIES) - created_count} already present."
            )
        )
