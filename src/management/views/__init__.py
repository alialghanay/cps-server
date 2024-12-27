from .cytology import CytologyViewSet
from .department import DepartmentViewSet
from .medical_facility import MedicalFacilityViewSet
from .organ import OrganViewSet, SubOrganViewSet
from .systems import SystemsViewSet
from .tumor import TumorViewSet
from .city import CityViewSet
from .nationality import NationalViewSet

__all__ = [
    
    # Facilities
    'MedicalFacilityViewSet',
    'DepartmentViewSet',

    # Countries
    'NationalViewSet',
    'CityViewSet',

    # Pathologies
    'TumorViewSet',
    'OrganViewSet',
    'SubOrganViewSet',
    'SystemsViewSet',
    'CytologyViewSet',
]
