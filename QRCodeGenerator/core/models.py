from django.db import models

# Create your models here.

class QRCodeAction(models.Model):
    ACTION_TYPES = (
        ('GENERATED', 'Generated'),
        ('SCANNED', 'Scanned'),
    )
    
    action_type = models.CharField(max_length=10, choices=ACTION_TYPES)
    content = models.TextField()
    image_url = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.action_type} - {self.content[:30]}..."
