from django.core.management.base import BaseCommand

from api.models import KBEntry


class Command(BaseCommand):

    help = "Seed the knowledge base"

    def handle(self, *args, **kwargs):

        entries = [
            (
                "What is select_related in Django ORM?",
                "select_related uses SQL JOINs to fetch related objects.",
                "database"
            ),
            (
                "How does prefetch_related work?",
                "prefetch_related fetches related records using separate queries.",
                "database"
            ),
            (
                "What is transaction.atomic()?",
                "transaction.atomic ensures database operations succeed or roll back together.",
                "database"
            ),
            (
                "What is a JWT token?",
                "JWT is a token format commonly used for API authentication.",
                "api"
            ),
            (
                "What are REST APIs?",
                "REST APIs expose resources through HTTP endpoints.",
                "api"
            ),
            (
                "What are Q objects in Django?",
                "Q objects allow complex database queries using AND and OR conditions.",
                "framework"
            ),
            (
                "What is Django REST Framework?",
                "Django REST Framework helps developers build REST APIs.",
                "framework"
            ),
            (
                "What is Docker?",
                "Docker packages applications into containers.",
                "cloud"
            ),
            (
                "What is PostgreSQL?",
                "PostgreSQL is an open-source relational database.",
                "database"
            ),
            (
                "What is cloud computing?",
                "Cloud computing provides computing resources over the internet.",
                "cloud"
            ),
            (
                "How do I optimize Django database queries?",
                "Use select_related and prefetch_related to reduce database queries.",
                "database"
            ),
        ]

        for question, answer, category in entries:

            KBEntry.objects.get_or_create(
                question=question,
                defaults={
                    "answer": answer,
                    "category": category
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Knowledge base seeded successfully."
            )
        )