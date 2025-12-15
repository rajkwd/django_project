from django.core.management.base import BaseCommand
from myapp.models import Car


class Command(BaseCommand):
    help = 'Adds sample cars to the database'

    def handle(self, *args, **options):
        cars_data = [
            {
                'name': 'Toyota Camry 2024',
                'brand': 'Toyota',
                'model': 'Camry',
                'year': 2024,
                'price_per_day': 45.00,
                'description': 'A reliable and comfortable sedan perfect for city driving and long trips. Features modern technology and excellent fuel economy.',
                'available': True
            },
            {
                'name': 'Honda Accord 2023',
                'brand': 'Honda',
                'model': 'Accord',
                'year': 2023,
                'price_per_day': 48.00,
                'description': 'Spacious and efficient sedan with advanced safety features. Great for families and business travel.',
                'available': True
            },
            {
                'name': 'BMW 3 Series 2024',
                'brand': 'BMW',
                'model': '3 Series',
                'year': 2024,
                'price_per_day': 85.00,
                'description': 'Luxury sedan with premium features, powerful engine, and exceptional driving experience. Perfect for those who want style and performance.',
                'available': True
            },
            {
                'name': 'Mercedes-Benz C-Class 2023',
                'brand': 'Mercedes-Benz',
                'model': 'C-Class',
                'year': 2023,
                'price_per_day': 90.00,
                'description': 'Elegant luxury sedan with cutting-edge technology and superior comfort. Ideal for business executives and special occasions.',
                'available': True
            },
            {
                'name': 'Ford Mustang 2024',
                'brand': 'Ford',
                'model': 'Mustang',
                'year': 2024,
                'price_per_day': 75.00,
                'description': 'Iconic sports car with powerful V8 engine and stunning design. Perfect for car enthusiasts and weekend getaways.',
                'available': True
            },
            {
                'name': 'Tesla Model 3 2024',
                'brand': 'Tesla',
                'model': 'Model 3',
                'year': 2024,
                'price_per_day': 95.00,
                'description': 'Electric vehicle with autopilot features, long range, and zero emissions. The future of driving is here.',
                'available': True
            },
            {
                'name': 'Audi A4 2023',
                'brand': 'Audi',
                'model': 'A4',
                'year': 2023,
                'price_per_day': 80.00,
                'description': 'Premium German engineering with quattro all-wheel drive. Perfect blend of luxury and performance.',
                'available': True
            },
            {
                'name': 'Nissan Altima 2024',
                'brand': 'Nissan',
                'model': 'Altima',
                'year': 2024,
                'price_per_day': 42.00,
                'description': 'Affordable and reliable sedan with great fuel economy. Perfect for daily commuting and weekend trips.',
                'available': True
            },
            {
                'name': 'Chevrolet Tahoe 2023',
                'brand': 'Chevrolet',
                'model': 'Tahoe',
                'year': 2023,
                'price_per_day': 110.00,
                'description': 'Large SUV with spacious interior and powerful towing capacity. Ideal for families and outdoor adventures.',
                'available': True
            },
            {
                'name': 'Jeep Wrangler 2024',
                'brand': 'Jeep',
                'model': 'Wrangler',
                'year': 2024,
                'price_per_day': 88.00,
                'description': 'Rugged off-road vehicle with removable doors and roof. Perfect for adventure seekers and outdoor enthusiasts.',
                'available': True
            },
            {
                'name': 'Hyundai Elantra 2024',
                'brand': 'Hyundai',
                'model': 'Elantra',
                'year': 2024,
                'price_per_day': 38.00,
                'description': 'Modern compact sedan with excellent value and comprehensive warranty. Great for first-time renters.',
                'available': True
            },
            {
                'name': 'Lexus ES 350 2023',
                'brand': 'Lexus',
                'model': 'ES 350',
                'year': 2023,
                'price_per_day': 92.00,
                'description': 'Luxury sedan with plush interior and smooth ride. Perfect for those who appreciate comfort and refinement.',
                'available': True
            }
        ]

        created_count = 0
        for car_data in cars_data:
            car, created = Car.objects.get_or_create(
                name=car_data['name'],
                defaults=car_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Successfully created car: {car.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Car already exists: {car.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\nTotal cars created: {created_count}')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Total cars in database: {Car.objects.count()}')
        )

