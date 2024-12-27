from django.db import models

class City(models.Model):
    '''City model for storing city data.'''

    country = models.ForeignKey('management.National', on_delete=models.CASCADE)

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name