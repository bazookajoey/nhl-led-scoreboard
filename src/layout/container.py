



from layout.constraint import Constraint
from layout.constraint_type import ConstraintType
from layout.element import Element


class Container(Element):
    def __init__(self, allow_scaling = None):
        super().__init__(allow_scaling)

        self._inner_controls = []
        self._constraints = []

    def add_control(self, control: Element):
        self._inner_controls.append(control)

    def add_constraint(self, firstControl: Element, constraintType: ConstraintType, secondControl: Element, offset: int = None):
        self._constraints.append(Constraint(firstControl, constraintType, secondControl, offset))
