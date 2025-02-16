from django.core.exceptions import ValidationError
from django.test import TestCase
from management.models import City, National, MedicalFacility, Department, System, Organ, Cytology, Tumor, SubOrgan

class CityModelTest(TestCase):
    """Test the City model."""

    def setUp(self):
        """Set up test country and city."""
        self.national = National.objects.create(code="LY", country="Libya", name="ليبيا")
        self.city = City.objects.create(name="Tripoli", country=self.national)

    def test_city_creation(self):
        """Ensure city is created correctly."""
        self.assertEqual(self.city.name, "Tripoli")
        self.assertEqual(self.city.country.name, "ليبيا")

    def test_city_string_representation(self):
        """Ensure city string representation is the name."""
        self.assertEqual(str(self.city), "Tripoli")

class CytologyModelTest(TestCase):
    """Test Cytology model validation."""

    def setUp(self):
        """Set up valid cytology system and an invalid organ system."""
        self.valid_system = System.objects.create(name="Cytology System", type="cytology")
        self.invalid_system = System.objects.create(name="Organ System", type="organ")

    def test_valid_cytology(self):
        """Ensure cytology can be created with a valid system."""
        cytology = Cytology.objects.create(name="Test Cytology", system=self.valid_system)
        self.assertEqual(cytology.system.type, "cytology")

    def test_invalid_cytology_system(self):
        """Ensure error when assigning an organ system to cytology."""
        cytology = Cytology(name="Invalid Cytology", system=self.invalid_system)
        with self.assertRaises(ValidationError):
            cytology.clean()

class DepartmentModelTest(TestCase):
    """Test Department model."""

    def test_create_department(self):
        """Ensure a department can be created."""
        department = Department.objects.create(name="Radiology", description="Medical Imaging")
        self.assertEqual(department.name, "Radiology")

class MedicalFacilityModelTest(TestCase):
    """Test Medical Facility model."""

    def test_create_facility(self):
        """Ensure a medical facility can be created with a valid type."""
        facility = MedicalFacility.objects.create(name="City Hospital", type="hospital")
        self.assertEqual(facility.type, "hospital")

class NationalModelTest(TestCase):
    """Test National model for uniqueness and correct storage."""

    def test_create_national(self):
        """Ensure national entries can be created."""
        national = National.objects.create(code="EG", country="Egypt", name="مصر")
        self.assertEqual(national.code, "EG")

    def test_duplicate_national_code(self):
        """Ensure duplicate national codes are not allowed."""
        National.objects.create(code="US", country="United States", name="أمريكا")
        with self.assertRaises(Exception):  # IntegrityError due to unique constraint
            National.objects.create(code="US", country="United Kingdom", name="بريطانيا")

class OrganModelTest(TestCase):
    """Test Organ model validation."""

    def setUp(self):
        """Set up valid and invalid systems for organs."""
        self.valid_system = System.objects.create(name="Organ System", type="organ")
        self.invalid_system = System.objects.create(name="Cytology System", type="cytology")

    def test_valid_organ(self):
        """Ensure organ can be created with valid system."""
        organ = Organ.objects.create(name="Heart", system=self.valid_system)
        self.assertEqual(organ.system.type, "organ")

    def test_invalid_organ_system(self):
        """Ensure error when assigning a cytology system to organ."""
        organ = Organ(name="Brain", system=self.invalid_system)
        with self.assertRaises(ValidationError):
            organ.clean()

class SubOrganModelTest(TestCase):
    """Test SubOrgan model creation."""

    def setUp(self):
        """Set up organ and suborgan."""
        self.system = System.objects.create(name="Organ System", type="organ")
        self.organ = Organ.objects.create(name="Liver", system=self.system)

    def test_create_suborgan(self):
        """Ensure suborgan can be created under a valid organ."""
        suborgan = SubOrgan.objects.create(name="Liver Lobe", organ=self.organ)
        self.assertEqual(suborgan.organ.name, "Liver")

class SystemModelTest(TestCase):
    """Test System model constraints."""

    def test_create_system(self):
        """Ensure a system can be created."""
        system = System.objects.create(name="New System", type="organ")
        self.assertEqual(system.type, "organ")

    def test_duplicate_system_name_type(self):
        """Ensure duplicate system names with the same type are not allowed."""
        System.objects.create(name="Unique System", type="cytology")
        with self.assertRaises(Exception):  # IntegrityError due to unique_together
            System.objects.create(name="Unique System", type="cytology")

class TumorModelTest(TestCase):
    """Test Tumor model creation."""

    def test_create_tumor(self):
        """Ensure a tumor can be created."""
        tumor = Tumor.objects.create(name="Lung Cancer")
        self.assertEqual(tumor.name, "Lung Cancer")