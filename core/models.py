from django.db import models

class SecurityIncident(models.Model):

    SEVERITY_CHOICES = [
        ('ALTA', 'Alta'),
        ('MITJANA', 'Mitjana'),
        ('BAIXA', 'Baixa'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    severity = models.CharField(
        max_length=10, 
        choices=SEVERITY_CHOICES, 
        default='MITJANA'
    )
    detected_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
