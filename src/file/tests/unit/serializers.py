from django.test import TestCase
from file.models import File, ClinicData, Diagnosis, Sample, SampleType
from management.models import MedicalFacility, Department, Tumor,  SubOrgan, Cytology, System, National, Organ
from file.serializers import FileSerializer, ClinicDataSerializer, DiagnosisSerializer
from user.models import Patient, Employee, Doctor
from rest_framework.exceptions import ValidationError
from django.contrib.contenttypes.models import ContentType
from file.serializers import SampleSerializer

class ClinicDataSerializerTest(TestCase):
    """Test case for ClinicDataSerializer."""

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

    def test_clinic_data_serialization(self):
        """Ensure ClinicDataSerializer serializes data correctly."""
        serializer = ClinicDataSerializer(instance=self.clinic_data)
        data = serializer.data

        self.assertEqual(data["histroy"], "Past illness details")
        self.assertEqual(data["medicalFacilityName"], "City Hospital")  # ✅ Check camelCase conversion
        self.assertTrue(data["hivStatus"])
        self.assertFalse(data["hcvStatus"])
        self.assertTrue(data["hbvStatus"])

    def test_clinic_data_deserialization(self):
        """Ensure ClinicDataSerializer deserializes data correctly."""
        input_data = {
            "histroy": "Updated history",
            "medicalFacility": self.facility.id,
            "department": self.department.id,
            "doctor": "Dr. Jane Doe",
            "hivStatus": False,
            "hcvStatus": True,
            "hbvStatus": False
        }

        serializer = ClinicDataSerializer(data=input_data)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        instance = serializer.save()
        self.assertEqual(instance.histroy, "Updated history")
        self.assertEqual(instance.doctor, "Dr. Jane Doe")
        self.assertFalse(instance.hiv_status)
        self.assertTrue(instance.hcv_status)
        self.assertFalse(instance.hbv_status)


class DiagnosisSerializerTest(TestCase):
    """Test case for DiagnosisSerializer."""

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

    def test_diagnosis_serialization(self):
        """Ensure DiagnosisSerializer serializes data correctly."""
        serializer = DiagnosisSerializer(instance=self.diagnosis)
        data = serializer.data

        self.assertEqual(data["macroscopic"], "Macroscopic details")
        self.assertEqual(data["microscopic"], "Microscopic details")
        self.assertEqual(data["diagnosis"], "Malignant Tumor")
        self.assertEqual(data["tumorType"], self.tumor.id)  # ✅ Ensure primary key relation is serialized correctly
        self.assertTrue(data["reserve"])
        self.assertFalse(data["isApproved"])  # ✅ Check camelCase conversion

    def test_diagnosis_deserialization(self):
        """Ensure DiagnosisSerializer deserializes data correctly."""
        input_data = {
            "macroscopic": "Updated macroscopic details",
            "microscopic": "Updated microscopic details",
            "diagnosis": "Updated diagnosis",
            "tumorType": self.tumor.id,
            "reserve": False,
        }

        serializer = DiagnosisSerializer(data=input_data)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        instance = serializer.save()

        self.assertEqual(instance.macroscopic, "Updated macroscopic details")
        self.assertEqual(instance.microscopic, "Updated microscopic details")
        self.assertEqual(instance.diagnosis, "Updated diagnosis")
        self.assertFalse(instance.reserve)

class FileSerializerTest(TestCase):
    """Test case for FileSerializer."""

    def setUp(self):
        """Set up related models before running tests."""
        self.nationality = National.objects.create(code="LY", country="Libya", name="ليبيا")

        self.patient = Patient.objects.create(
            username="patient1",
            email="patient1@example.com",
            password="securepass",
            nationality=self.nationality,
            id_or_passport="12345678901",
            phone_number="0912345678"
        )
        self.creator = Employee.objects.create(username="admin", email="admin@example.com", password="adminpass", role="admin")
        self.sho_doctor = Doctor.objects.create(username="sho_doctor", email="sho@example.com", password="shopass", role="sho")
        self.tumor = Tumor.objects.create(name="Lung Cancer")

        self.diagnosis = Diagnosis.objects.create(
            macroscopic="Macroscopic details",
            microscopic="Microscopic details",
            diagnosis="Malignant Tumor",
            tumor_type=self.tumor,
            reserve=True,
            is_approved=False
        )

        self.file = File.objects.create(
            created_by=self.creator,
            patient=self.patient,
            diagnosis=self.diagnosis,
            assigned_sho=self.sho_doctor,
            status="assigned"
        )

    def test_file_serialization(self):
        """Ensure FileSerializer serializes data correctly."""
        serializer = FileSerializer(instance=self.file)
        data = serializer.data

        self.assertEqual(data["status"], "waiting_approval")
        self.assertEqual(data["createdBy"]["username"], "admin")
        self.assertEqual(data["assignedSho"]["username"], "sho_doctor")

    def test_file_deserialization(self):
        """Ensure FileSerializer deserializes and validates correctly."""
        input_data = {
            "patient": {
                "username": "patient1",
                "email": "patient1@example.com",
                "idOrPassport": "12345678901",
                "phoneNumber": "0912345678"
            },
            "diagnosis": {
                "macroscopic": "Macroscopic details",
                "microscopic": "Microscopic details",
                "diagnosis": "Malignant Tumor",
                "tumorType": self.tumor.id,
                "reserve": True
            },
            "assignedSho": self.sho_doctor.id
        }

        serializer = FileSerializer(data=input_data)
        self.assertFalse(serializer.is_valid())  # ❌ Expected failure since `clinic_data` is missing

class SampleSerializerTest(TestCase):
    """Test case for SampleSerializer."""

    def setUp(self):
        """Set up related models before running tests."""
        self.system = System.objects.create(name="Digestive System", type="organ")
        self.organ = Organ.objects.create(name="Liver", system=self.system)
        self.suborgan = SubOrgan.objects.create(name="Liver Lobe", organ=self.organ)
        self.cytology = Cytology.objects.create(name="Cytology Test", system=System.objects.create(name="Cytology System", type="cytology"))

    def test_create_invalid_cytology_sample(self):
        """Ensure an error is raised if cytology sample is not linked to Cytology model."""
        input_data = {
            "sampleDate": "2024-02-09",
            "sampleType": "cytology",
            "specimen": "Some Specimen",
            "sampleSource": self.suborgan.id  # ❌ Incorrect source for cytology
        }

        serializer = SampleSerializer(data=input_data)
        self.assertFalse(serializer.is_valid())  # ✅ Expect failure
        self.assertIn("sample_source", serializer.errors)