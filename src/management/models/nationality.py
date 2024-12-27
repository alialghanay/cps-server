from django.db import models

class National(models.Model):
    '''National model for storing data.'''
    code = models.CharField(max_length=10, unique=True)

    country = models.CharField(max_length=50)

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name