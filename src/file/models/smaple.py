from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

class SampleType(models.TextChoices):
    
    HISTOLOGY = 'histology', 'Histology'
    
    SECOND_OPINION = 'second_openion', 'Second Opinion'
    
    GENETIC = 'genetic', 'Genetic'
    
    CYTOLOGY = 'cytology', 'Cytology'
    
    IMMUNOHISTOCHEMISTRY = 'immunohistochemistry', 'Immunohistochemistry'
    
    REVISION = 'revision', 'Revision'

class Sample(models.Model):
    sample_date = models.DateField()
    sample_arrival_time = models.TimeField()
    sample_type = models.CharField(
        max_length=50,
        choices=SampleType.choices,
        default=SampleType.HISTOLOGY
    )
    specimen = models.CharField(max_length=255)
    
    # Generic Foreign Key
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)

    object_id = models.PositiveIntegerField()
    
    related_object = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return f"Sample {self.sample_type} on {self.sample_date}"

# ('histology', 'Histology'),
# ('second openion', 'Second Openion'),
# ('genetic', 'Genetic'),
# ('cytology', 'Cytology'),
# ('immunohistochemistry', 'Immunohistochemistry'),
# ('flow cytometry', 'Flow Cytometry'),
# ('molecular', 'Molecular'),
# ('microbiology', 'Microbiology'),
# ('biochemistry', 'Biochemistry'),
# ('hematology', 'Hematology'),
# ('serology', 'Serology'),
# ('virology', 'Virology'),
# ('parasitology', 'Parasitology'),
# ('toxicology', 'Toxicology'),
# ('endocrinology', 'Endocrinology'),
# ('urinalysis', 'Urinalysis'),
# ('cytogenetics', 'Cytogenetics'),
# ('immunology', 'Immunology'),
# ('coagulation', 'Coagulation'),
# ('blood bank', 'Blood Bank'),
# ('molecular genetics', 'Molecular Genetics'),
# ('molecular pathology', 'Molecular Pathology'),
# ('molecular microbiology', 'Molecular Microbiology'),
# ('molecular oncology', 'Molecular Oncology'),
# ('molecular virology', 'Molecular Virology'),
# ('molecular hematology', 'Molecular Hematology'),
# ('molecular genetics', 'Molecular Genetics'),
# ('molecular cytogenetics', 'Molecular Cytogenetics'),
# ('molecular immunology', 'Molecular Immunology'),
# ('molecular endocrinology', 'Molecular Endocrinology'),
# ('molecular toxicology', 'Molecular Toxicology'),
# ('molecular serology', 'Molecular Serology'),
# ('molecular parasitology', 'Molecular Parasitology'),
# ('molecular urinalysis', 'Molecular Urinalysis'),
# ('molecular coagulation', 'Molecular Coagulation'),
# ('molecular blood bank', 'Molecular Blood Bank'),
# ('molecular genetics', 'Molecular Genetics'),
# ('molecular pathology', 'Molecular Pathology'),
# ('molecular microbiology', 'Molecular Microbiology'),
# ('molecular oncology', 'Molecular Oncology'),
# ('molecular virology', 'Molecular Virology'),
# ('molecular hematology', 'Molecular Hematology'),
# ('molecular genetics', 'Molecular Genetics'),
# ('molecular cytogenetics', 'Molecular Cytogenetics'),