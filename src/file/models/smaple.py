from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from management.models import SubOrgan, Cytology

class SampleType(models.TextChoices):
    
    HISTOLOGY = 'histology', 'Histology'
    
    SECOND_OPINION = 'second_openion', 'Second Opinion'
    
    GENETIC = 'genetic', 'Genetic'
    
    CYTOLOGY = 'cytology', 'Cytology'
    
    IMMUNOHISTOCHEMISTRY = 'immunohistochemistry', 'Immunohistochemistry'
    
    REVISION = 'revision', 'Revision'

class Sample(models.Model):
    """Model for Sample."""
    sample_date = models.DateField()

    sample_arrival_time = models.TimeField()

    sample_type = models.CharField(
        max_length=50,
        choices=SampleType.choices,
        default=SampleType.HISTOLOGY
    )

    specimen = models.CharField(max_length=255)
    
    # Generic Foreign Key for where the sample is taken from
    content_type = models.ForeignKey(ContentType, blank=True, null=True, on_delete=models.SET_NULL)

    object_id = models.PositiveIntegerField()
    
    sample_source = GenericForeignKey('content_type', 'object_id')

    # Add image field for sample pictures
    image = models.ImageField(
        upload_to='samples/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name=_("Sample Image"),
        help_text=_("Optional image of the sample."),
    )

    def __str__(self):
        return f"Sample {self.sample_type} on {self.sample_date}"
    
    def clean(self):
        """Custom validation to ensure valid related_object."""
        if not self.related_object:
            raise ValidationError("The related object is required.")
        if self.sample_type == SampleType.CYTOLOGY and not isinstance(self.related_object, Cytology):
            raise ValidationError("Cytology samples must be related to a Cytology object.")
        if self.sample_type != SampleType.CYTOLOGY and not isinstance(self.related_object, SubOrgan):
            raise ValidationError(f"{self.sample_type} samples must be related to a SubOrgan object.")
        
    def save(self, *args, **kwargs):
        '''Override save method to call clean method before saving.'''
        self.clean()
        super().save(*args, **kwargs)