



from layout.element import Element


class Constraint(Element):
    def __init__(self, allow_scaling = None):
        super().__init__(allow_scaling)

        self._inner_controls = []
