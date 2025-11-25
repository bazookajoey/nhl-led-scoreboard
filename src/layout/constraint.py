

from layout.constraint_type import ConstraintType
from layout.element import Element


class Constraint():
    def __init__(self, firstControl: Element, constraintType: ConstraintType, secondControl: Element, offset: int = None):
        self._first_control = firstControl
        self._constraint_type = constraintType
        self._second_control = secondControl
        self._offset: int = 0
        if (offset is not None):
            self._offset = offset

        self._has_resolved = False 