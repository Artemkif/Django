import csv
from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_date
from django.utils.text import slugify
from phone.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV файла'

    def handle(self, *args, **options):
        try:
            with open('phones.csv', 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')

                count = 0
                for row in reader:
                    phone_id = int(row['id'])
                    name = row['name']
                    image = row['image']
                    price = int(row['price'])
                    release_date = parse_date(row['release_date'])
                    lte_exists = row['lte_exists'].lower() == 'true'
                    slug = slugify(name)

                    phone, created = Phone.objects.update_or_create(
                        id=phone_id,
                        defaults={
                            'name': name,
                            'image': image,
                            'price': price,
                            'release_date': release_date,
                            'lte_exists': lte_exists,
                            'slug': slug
                        }
                    )

                    if created:
                        self.stdout.write(f'✓ Добавлен: {phone.name}')
                        count += 1
                    else:
                        self.stdout.write(f'↻ Обновлен: {phone.name}')

                self.stdout.write(self.style.SUCCESS(f'Готово! Импортировано: {count} телефонов'))

        except FileNotFoundError:
            self.stdout.write(self.style.ERROR('❌ Файл phones.csv не найден!'))
            self.stdout.write('Создайте файл phones.csv в корне проекта:')
            self.stdout.write('id;name;image;price;release_date;lte_exists')