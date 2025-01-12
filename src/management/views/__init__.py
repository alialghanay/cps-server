from .cytology import CytologyViewSet, CytologyNamesViewSet
from .department import DepartmentViewSet, DepartmentNamesViewSet
from .medical_facility import MedicalFacilityViewSet, MedicalFacilityNameViewSet
from .organ import OrganViewSet, SubOrganViewSet, SubOrganNamesViewSet
from .systems import SystemsViewSet
from .tumor import TumorViewSet
from .city import CityViewSet
from .nationality import NationalViewSet

__all__ = [
    
    # Facilities
    'MedicalFacilityViewSet',
    'MedicalFacilityNameViewSet',
    'DepartmentViewSet',
    'DepartmentNamesViewSet',

    # Countries
    'NationalViewSet',
    'CityViewSet',

    # Pathologies
    'TumorViewSet',
    'OrganViewSet',
    'SubOrganViewSet',
    'SubOrganNamesViewSet',
    'SystemsViewSet',
    'CytologyViewSet',
    'CytologyNamesViewSet',
]
