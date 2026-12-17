from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from library.models import Author, Book

fake = Faker()


class Command(BaseCommand):
    help = 'Create 50 random books'

    def handle(self, *args, **kwargs):

        authors = list(Author.objects.all())

        if not authors:
            self.stdout.write(
                self.style.ERROR("No authors found in database!")
            )
            return

        books = []

        for i in range(50):
            book = Book(
                title=fake.sentence(nb_words=4),
                publication_year=fake.random_int(
                    min=1900,
                    max=timezone.now().year
                ),
                author=fake.random_element(authors)
            )

            books.append(book)

        Book.objects.bulk_create(books)

        self.stdout.write(
            self.style.SUCCESS("Successfully created 50 books!")
        )