import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'flight_system.settings')
django.setup()

from routes.models import Airport, Route

def clean():
    Route.objects.all().delete()
    Airport.objects.all().delete()
    print("Database cleaned.")

def populate():
    # Create Airports
    a = Airport.objects.create(code='A')
    b = Airport.objects.create(code='B')
    c = Airport.objects.create(code='C')
    d = Airport.objects.create(code='D')
    e = Airport.objects.create(code='E')
    
    # Create Routes
    # A -> Left -> B
    Route.objects.create(source=a, destination=b, position='left', duration=60, distance=150)
    # A -> Right -> C
    Route.objects.create(source=a, destination=c, position='right', duration=100, distance=250)
    
    # B -> Left -> D
    Route.objects.create(source=b, destination=d, position='left', duration=40, distance=100)
    
    # C -> Right -> E
    Route.objects.create(source=c, destination=e, position='right', duration=80, distance=200)
    
    # Cross connection for interesting paths
    # B -> Right -> E (Shortcut to E? 60+120=180 vs A->C->E 100+80=180. Let's make it shorter: 50)
    Route.objects.create(source=b, destination=e, position='right', duration=50, distance=120)

    print("Test data populated.")

if __name__ == '__main__':
    clean()
    populate()
