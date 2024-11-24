from django.db import models

class System(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Organ(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, blank=True, null=True)
    system = models.ForeignKey(System, on_delete=models.CASCADE, related_name="organs")

    def __str__(self):
        return f"{self.code} - {self.name}" if self.code else self.name

class SubOrgan(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, blank=True, null=True) 
    organ = models.ForeignKey(Organ, on_delete=models.CASCADE, related_name="suborgans")

    def __str__(self):
        return f"{self.code} - {self.name}" if self.code else self.name