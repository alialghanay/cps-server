from rest_framework.test import APITestCase
from management.models import (
    City, Cytology, Department, MedicalFacility,
    National, Organ, SubOrgan, System, Tumor
)
from management.serializers import (
    CitySerializer, CytologySerializer, CytologyNamesSerializer, DepartmentSerializer,
    MedicalFacilitySerializer, MedicalFacilityNameSerializer, NationalSerializer,
    OrganSerializer, SubOrganSerializer, SubOrganNamesSerializer, SystemsSerializer, TumorSerializer
)

class CitySerializerTest(APITestCase):
    """Test the City serializer"""

    def setUp(self):
        self.city = City.objects.create(name="Tripoli", country=National.objects.create(code="LY", country="Libya", name="ليبيا"))

    def test_city_serializer(self):
        """Test that CitySerializer correctly serializes a City object"""
        serializer = CitySerializer(instance=self.city)
        data = serializer.data
        self.assertEqual(data["name"], "Tripoli")
        self.assertEqual(data["country"], self.city.country.id)


class CytologySerializerTest(APITestCase):
    """Test the Cytology serializer"""

    def setUp(self):
        self.system = System.objects.create(name="Cytology System", type="cytology")
        self.cytology = Cytology.objects.create(name="Pap Smear", system=self.system)

    def test_cytology_serializer(self):
        """Test CytologySerializer"""
        serializer = CytologySerializer(instance=self.cytology)
        data = serializer.data
        self.assertEqual(data["name"], "Pap Smear")
        self.assertEqual(data["system"], self.system.id)

    def test_cytology_names_serializer(self):
        """Test CytologyNamesSerializer returns formatted name"""
        serializer = CytologyNamesSerializer(instance=self.cytology)
        data = serializer.data
        self.assertEqual(data["name"], "Pap Smear - Cytology System")


class DepartmentSerializerTest(APITestCase):
    """Test the Department serializer"""

    def setUp(self):
        self.department = Department.objects.create(name="Radiology", description="Medical Imaging")

    def test_department_serializer(self):
        """Test DepartmentSerializer"""
        serializer = DepartmentSerializer(instance=self.department)
        data = serializer.data
        self.assertEqual(data["name"], "Radiology")
        self.assertEqual(data["description"], "Medical Imaging")


class MedicalFacilitySerializerTest(APITestCase):
    """Test the MedicalFacility serializer"""

    def setUp(self):
        self.facility = MedicalFacility.objects.create(name="City Hospital", type="hospital")

    def test_medical_facility_serializer(self):
        """Test MedicalFacilitySerializer"""
        serializer = MedicalFacilitySerializer(instance=self.facility)
        data = serializer.data
        self.assertEqual(data["name"], "City Hospital")
        self.assertEqual(data["type"], "hospital")

    def test_medical_facility_name_serializer(self):
        """Test MedicalFacilityNameSerializer returns formatted name"""
        serializer = MedicalFacilityNameSerializer(instance=self.facility)
        data = serializer.data
        self.assertEqual(data["name"], "City Hospital - hospital")


class NationalSerializerTest(APITestCase):
    """Test the National serializer"""

    def setUp(self):
        self.national = National.objects.create(code="EG", country="Egypt", name="مصر")

    def test_national_serializer(self):
        """Test NationalSerializer"""
        serializer = NationalSerializer(instance=self.national)
        data = serializer.data
        self.assertEqual(data["code"], "EG")
        self.assertEqual(data["country"], "Egypt")
        self.assertEqual(data["name"], "مصر")


class OrganSerializerTest(APITestCase):
    """Test the Organ serializer"""

    def setUp(self):
        self.system = System.objects.create(name="Organ System", type="organ")
        self.organ = Organ.objects.create(name="Heart", system=self.system)

    def test_organ_serializer(self):
        """Test OrganSerializer"""
        serializer = OrganSerializer(instance=self.organ)
        data = serializer.data
        self.assertEqual(data["name"], "Heart")
        self.assertEqual(data["system"], self.system.id)


class SubOrganSerializerTest(APITestCase):
    """Test the SubOrgan serializer"""

    def setUp(self):
        self.system = System.objects.create(name="Organ System", type="organ")
        self.organ = Organ.objects.create(name="Liver", system=self.system)
        self.suborgan = SubOrgan.objects.create(name="Liver Lobe", organ=self.organ)

    def test_suborgan_serializer(self):
        """Test SubOrganSerializer"""
        serializer = SubOrganSerializer(instance=self.suborgan)
        data = serializer.data
        self.assertEqual(data["name"], "Liver Lobe")
        self.assertEqual(data["organ"], self.organ.id)

    def test_suborgan_names_serializer(self):
        """Test SubOrganNamesSerializer returns formatted name"""
        serializer = SubOrganNamesSerializer(instance=self.suborgan)
        data = serializer.data
        self.assertEqual(data["name"], "Liver Lobe - Liver")


class SystemSerializerTest(APITestCase):
    """Test the System serializer"""

    def setUp(self):
        self.system = System.objects.create(name="Respiratory", type="organ")

    def test_system_serializer(self):
        """Test SystemsSerializer"""
        serializer = SystemsSerializer(instance=self.system)
        data = serializer.data
        self.assertEqual(data["name"], "Respiratory")
        self.assertEqual(data["type"], "organ")


class TumorSerializerTest(APITestCase):
    """Test the Tumor serializer"""

    def setUp(self):
        self.tumor = Tumor.objects.create(name="Lung Cancer")

    def test_tumor_serializer(self):
        """Test TumorSerializer"""
        serializer = TumorSerializer(instance=self.tumor)
        data = serializer.data
        self.assertEqual(data["name"], "Lung Cancer")