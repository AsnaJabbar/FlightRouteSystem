import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'flight_system.settings')
django.setup()

from routes.models import Airport, Route

def clear():
    Route.objects.all().delete()
    Airport.objects.all().delete()
    print("All routes and airports have been deleted.")

if __name__ == '__main__':
    clear()
