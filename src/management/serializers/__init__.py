from .cytology import CytologySerializer
from .departments import DepartmentSerializer
from .medical_facility import MedicalFacilitySerializer
from .organ import OrganSerializer, SubOrganSerializer
from .systems import SystemsSerializer
from .tumor import TumorSerializer
from .nationality import NationalSerializer
from .city import CitySerializer

__all__ = [
    
    # Facilities
    'MedicalFacilitySerializer',
    'DepartmentSerializer',
    
    # Countries
    'NationalSerializer',
    'CitySerializer',
    
    # Pathologies
    'TumorSerializer',
    'OrganSerializer',
    'SubOrganSerializer',
    'SystemsSerializer',
    'CytologySerializer',
]