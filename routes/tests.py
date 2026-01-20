from django.test import TestCase, Client
from django.urls import reverse
from .models import Airport, Route
from .utils import find_nth_node, find_longest_duration_node, find_shortest_path

class CoreLogicTests(TestCase):
    def setUp(self):
        self.a = Airport.objects.create(code='A')
        self.b = Airport.objects.create(code='B')
        self.c = Airport.objects.create(code='C')
        self.d = Airport.objects.create(code='D')
        
        # A -> Left -> B (60)
        Route.objects.create(source=self.a, destination=self.b, position='left', duration=60, distance=150)
        # A -> Right -> C (100)
        Route.objects.create(source=self.a, destination=self.c, position='right', duration=100, distance=250)
        # B -> Left -> D (40)
        Route.objects.create(source=self.b, destination=self.d, position='left', duration=40, distance=100)

    def test_find_nth_node(self):
        # 1st Left from A should be B
        node, path = find_nth_node('A', 1, 'left')
        self.assertEqual(node, 'B')
        
        # 2nd Left from A should be D (A->B->D)
        node, path = find_nth_node('A', 2, 'left')
        self.assertEqual(node, 'D')
        
        # 1st Right from A should be C
        node, path = find_nth_node('A', 1, 'right')
        self.assertEqual(node, 'C')
        
        # 2nd Right from A should be None
        node, path = find_nth_node('A', 2, 'right')
        self.assertIsNone(node)

    def test_find_longest_duration(self):
        # From A: 
        # A->B (60) -> D (40) = 100
        # A->C (100) = 100
        # Longest should handle ties or max. Let's make C further.
        
        e = Airport.objects.create(code='E')
        Route.objects.create(source=self.c, destination=e, position='right', duration=50, distance=100)
        # Now A->C->E is 100+50=150.
        
        node, duration, path = find_longest_duration_node('A')
        self.assertEqual(node, 'E')
        self.assertEqual(duration, 150)
        
    def test_shortest_path(self):
        # A->B (60), B->D (40). A->D = 100.
        # Add shortcut A->D (90)
        Route.objects.create(source=self.a, destination=self.d, position='right', duration=90, distance=200)
        
        cost, path = find_shortest_path('A', 'D')
        self.assertEqual(cost, 90)
        self.assertEqual(path, ['A', 'D'])

class ViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.a = Airport.objects.create(code='A')

    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')

    def test_add_route_view(self):
        response = self.client.get(reverse('add_route'))
        self.assertEqual(response.status_code, 200)
