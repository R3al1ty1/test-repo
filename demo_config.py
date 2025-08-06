"""
Модуль содержит параметры необходимые для инициализации сервиса демонстрационными данными.
"""

from lib.clients.ap_social_graph.nodes import (
    EmployeeNode,
    EmploymentType,
    OrgUnitNode,
    OrgUnitType,
    PersonNode,
)
from lib.experiment.models.config import YAMLConfig
from lib.experiment.models.experiment import ExperimentType
from lib.metrics.metrics_presentation import HashedSlice
from lib.metrics.models.dimension import Dimension
from lib.metrics.models.metrics import MetricRaw
from lib.metrics.models.sourсe import ValidatedSource
from lib.metrics.types import (
    MetricsSetName,
    PresetName,
    SlicesSetName,
)
from lib.user.models import ROBOT_USER


# org structure
sg_org_unit = OrgUnitNode(
    **{
        'uuid': 'a2a257bc-482c-4b77-b2b5-f5e4486e3ae2',
        'attributes': {
            'type': OrgUnitType.UNIT,
            'name': 'Trisigma',
            'dissmissed': False,
            'is_draft': False,
        },
    }
)

sg_person = PersonNode(
    **{
        'uuid': '3dac519c-43f7-4181-9254-7f55b6ed75ba',
        'attributes': {
            'name': 'Demo User',
            'last_name': '',
            'login': 'demo',
            'email': 'demo@trisigma.ru',
        },
    }
)

sg_employee = EmployeeNode(
    **{
        'uuid': '5a83abce-21e2-475e-bf8c-0d8edc0f4176',
        'attributes': {
            'type_of_employment': EmploymentType.FULL_TIME_POSITION,
            'functional_line_name': None,
            'public_position_name': None,
        },
        'org_units': {sg_org_unit},
        'persons': {sg_person},
    }
)

sg_person.hired_as_employees.add(sg_employee)
sg_org_unit.employees.add(sg_employee)

# common ids
user_id = ROBOT_USER.id
unit_id = 1

# metrics stuff
dimensions: list[Dimension] = []

sources: list[ValidatedSource] = []

metrics: list[MetricRaw] = []

slices: list[HashedSlice] = []

metric_sets: dict[MetricsSetName, YAMLConfig] = {}

slices_sets: dict[SlicesSetName, YAMLConfig] = {}

presets: dict[PresetName, dict[MetricsSetName, list[SlicesSetName]]] = {}

# experiments
experiment_overrides = {
    # constrained parameters
    'type': ExperimentType.REGULAR,  # only regular experiments
    'use_exposed_only': True,  # only exposed
    'use_all_traffic': True,  # exclusive split disabled
    'use_holdout_name': None,  # no holdouts
    'analyze_holdout_name': None,
    # deprecated params
    'layer_name': None,
    'aa_days': 0,
    'max_traffic_percent': None,
}

