from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from .clinic_data import ClinicData
from .diagnosis import Diagnosis
from .smaple import Sample
from user.models import Patient, User
from datetime import datetime
import logging
logger = logging.getLogger(__name__)


class File(models.Model):
    """Model for File."""

    # Generic Foreign Key for the user who created the file
    content_type = models.ForeignKey(
        ContentType,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        limit_choices_to={'model__in': ['admin', 'doctor', 'reception']}
    )
    object_id = models.PositiveIntegerField()
    created_by = GenericForeignKey('content_type', 'object_id')

    # patient that the file belongs
    patient = models.ForeignKey(
        Patient,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='patient_files'
    )

    clinic_data = models.ForeignKey(ClinicData, blank=True, null=True, on_delete=models.SET_NULL)
    diagnosis = models.ForeignKey(Diagnosis, blank=True, null=True, on_delete=models.SET_NULL)
    sample = models.ManyToManyField(Sample)

    created_at = models.DateTimeField(auto_now_add=True)

    # Unique file number
    file_no = models.CharField(max_length=50, unique=True, blank=True, null=True)

    # File status
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('assigned', 'Assigned to SHO/DataEntry'),
        ('waiting_approval', 'Waiting for Approval'),
        ('ready_download', 'Ready for Download'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    # Last updated by
    updated_by = models.ForeignKey(
        User,
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='updated_files'
    )

     # Track who is assigned as SHO
    assigned_sho = models.ForeignKey(
        'user.Doctor',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='assigned_sho_files'
    )

    # Track who is assigned as Data Entry
    assigned_data_entry = models.ForeignKey(
        'user.Employee',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='assigned_data_entry_files'
    )
    
    referring_doctors = models.ForeignKey(
        'user.Doctor',
        blank=True,
        null=True,
        on_delete=models.SET_NULL,
        related_name='referring_diagnoses'
        )


    def save(self, *args, **kwargs):
        previous_status = self.status
        # Generate file_no if not provided
        if not self.file_no:
            current_year = datetime.now().year
            # Count files created in the current year
            year_files_count = File.objects.filter(created_at__year=current_year).count() + 1
            self.file_no = f"H {year_files_count} {current_year}"


        # Update status based on conditions
        if self.diagnosis and not self.diagnosis.is_approved:
            self.status = 'waiting_approval'
        elif self.diagnosis and self.diagnosis.is_approved:
            self.status = 'ready_download'
        elif self.assigned_sho or self.assigned_data_entry:
            self.status = 'assigned'
        else:
            self.status = 'pending'
        
        logger.info(f"File {self.file_no}: Status changed from {previous_status} to {self.status}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"File {self.file_no} created by {self.created_by}"