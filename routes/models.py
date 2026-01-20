from django.db import models

class Airport(models.Model):
    code = models.CharField(max_length=10, primary_key=True, help_text="Unique Airport Code (e.g., Jfk, LHR)")

    def __str__(self):
        return self.code

class Route(models.Model):
    POSITION_CHOICES = [
        ('left', 'Left'),
        ('right', 'Right'),
    ]

    source = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='outgoing_routes')
    destination = models.ForeignKey(Airport, on_delete=models.CASCADE, related_name='incoming_routes')
    position = models.CharField(max_length=5, choices=POSITION_CHOICES, help_text="Direction from source to destination")
    duration = models.IntegerField(help_text="Duration in minutes")
    distance = models.IntegerField(default=0, help_text="Distance in kilometers")

    def __str__(self):
        return f"{self.source} -> {self.destination} ({self.position})"
