from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.contenttypes.models import ContentType
from django.utils.timezone import now
from datetime import datetime, timedelta
from user.models import Patient, Doctor, Employee, User
from management.models import System, MedicalFacility, Department, Tumor, Cytology, SubOrgan, Organ
from file.models import ClinicData, Diagnosis, File, Sample, SampleType
import logging

logger = logging.getLogger(__name__)

class ClinicDataModelTest(TestCase):
    """Test case for the ClinicData model."""

    def setUp(self):
        """Set up related models before running tests."""
        self.facility = MedicalFacility.objects.create(name="City Hospital", type="hospital")
        self.department = Department.objects.create(name="Radiology", description="Medical Imaging")

        self.clinic_data = ClinicData.objects.create(
            histroy="Past illness details",
            medical_facility=self.facility,
            department=self.department,
            doctor="Dr. John Doe",
            hiv_status=True,
            hcv_status=False,
            hbv_status=True
        )

    def test_clinic_data_creation(self):
        """Ensure ClinicData is created properly."""
        self.assertEqual(self.clinic_data.histroy, "Past illness details")
        self.assertEqual(self.clinic_data.medical_facility.name, "City Hospital")
        self.assertEqual(self.clinic_data.department.name, "Radiology")
        self.assertTrue(self.clinic_data.hiv_status)
        self.assertFalse(self.clinic_data.hcv_status)
        self.assertTrue(self.clinic_data.hbv_status)

    def test_clinic_data_string_representation(self):
        """Ensure string representation is the history."""
        self.assertEqual(str(self.clinic_data), "Past illness details")


class DiagnosisModelTest(TestCase):
    """Test case for the Diagnosis model."""

    def setUp(self):
        """Set up related tumor model before running tests."""
        self.tumor = Tumor.objects.create(name="Lung Cancer")

        self.diagnosis = Diagnosis.objects.create(
            macroscopic="Macroscopic details",
            microscopic="Microscopic details",
            diagnosis="Malignant Tumor",
            tumor_type=self.tumor,
            reserve=True,
            is_approved=False
        )

    def test_diagnosis_creation(self):
        """Ensure Diagnosis is created correctly."""
        self.assertEqual(self.diagnosis.macroscopic, "Macroscopic details")
        self.assertEqual(self.diagnosis.microscopic, "Microscopic details")
        self.assertEqual(self.diagnosis.diagnosis, "Malignant Tumor")
        self.assertTrue(self.diagnosis.reserve)
        self.assertFalse(self.diagnosis.is_approved)

    def test_diagnosis_timestamp(self):
        """Ensure timestamp is automatically set."""
        self.assertIsNotNone(self.diagnosis.timestamp)


class FileModelTest(TestCase):
    """Test case for the File model."""

    def setUp(self):
        """Set up related models before running tests."""
        self.patient = Patient.objects.create(username="patient1", email="patient1@example.com", password="securepass")
        self.creator = Employee.objects.create(username="admin", email="admin@example.com", password="adminpass", role="admin")
        self.sho_doctor = Doctor.objects.create(username="sho_doctor", email="sho@example.com", password="shopass", role="sho")

        self.file = File.objects.create(
            created_by=self.creator,
            patient=self.patient,
            assigned_sho=self.sho_doctor,
            status="assigned"
        )

    def test_file_creation(self):
        """Ensure File is created correctly."""
        self.assertEqual(self.file.created_by.username, "admin")
        self.assertEqual(self.file.patient.username, "patient1")
        self.assertEqual(self.file.assigned_sho.username, "sho_doctor")
        self.assertEqual(self.file.status, "assigned")

    def test_file_number_generation(self):
        """Ensure file number is auto-generated if not provided."""
        current_year = datetime.now().year
        expected_file_no = f"H {File.objects.count()} {current_year}"
        self.assertEqual(self.file.file_no, expected_file_no)

    def test_file_status_logic(self):
        """Ensure status updates correctly based on conditions."""

        # Create a Diagnosis for the File
        diagnosis = Diagnosis.objects.create(
            macroscopic="Some macroscopic details",
            microscopic="Some microscopic details",
            diagnosis="Some diagnosis",
            tumor_type=None,
            is_approved=False
        )

        # Assign the diagnosis to the file
        self.file.diagnosis = diagnosis
        self.file.save()

        # The status should update to "waiting_approval"
        self.assertEqual(self.file.status, "waiting_approval")

        # Now approve the diagnosis
        diagnosis.is_approved = True
        diagnosis.save()
        
        # Save the file again
        self.file.save()

        # The status should now be "ready_download"
        self.assertEqual(self.file.status, "ready_download")


class SampleModelTest(TestCase):
    """Test case for the Sample model."""

    def setUp(self):
        """Set up related models before running tests."""
        self.suborgan = SubOrgan.objects.create(name="Liver Lobe", organ=Organ.objects.create(name="Liver", system=System.objects.create(name="Digestive System")))
        self.cytology = Cytology.objects.create(name="Cytology Test", system=System.objects.create(name="Cytology System", type="cytology"))

    def test_create_histology_sample(self):
        """Ensure histology sample is created correctly."""
        sample = Sample.objects.create(
            sample_date=datetime.now().date(),
            sample_type=SampleType.HISTOLOGY,
            specimen="Liver Tissue",
            content_type=ContentType.objects.get_for_model(SubOrgan),
            object_id=self.suborgan.id,
            sample_source=self.suborgan
        )
        self.assertEqual(sample.sample_type, SampleType.HISTOLOGY)
        self.assertEqual(sample.sample_source.name, "Liver Lobe")

    def test_create_invalid_sample_without_source(self):
        """Ensure an error is raised if sample source is missing."""
        sample = Sample(sample_date=datetime.now().date(), sample_type=SampleType.GENETIC)
        with self.assertRaises(ValidationError):
            sample.clean()

    def test_create_invalid_cytology_sample(self):
        """Ensure an error is raised if cytology sample is not linked to Cytology model."""
        sample = Sample(
            sample_date=datetime.now().date(),
            sample_type=SampleType.CYTOLOGY,
            content_type=ContentType.objects.get_for_model(SubOrgan),
            object_id=self.suborgan.id,
            sample_source=self.suborgan
        )
        with self.assertRaises(ValidationError):
            sample.clean()