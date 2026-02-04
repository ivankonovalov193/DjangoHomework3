import csv

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from phones.models import Phone


class Command(BaseCommand):
    def handle(self, *args, **options):
        Phone.objects.all().delete()

        with open('phones.csv', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=';')

            for row in reader:
                Phone.objects.create(
                    name=row['name'],
                    price=float(row['price']),
                    image=row['image'],
                    release_date=row['release_date'],
                    lte_exists=row['lte_exists'].lower() == 'true',
                    slug=slugify(row['name'])
                )

        self.stdout.write(self.style.SUCCESS('Телефоны успешно импортированы'))