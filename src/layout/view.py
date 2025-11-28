

from layout.container import Container


class View():
    def __init__(self, container: Container):
        self.intrinsic_rows = 32
        self.intrinsic_cols = 64
        self.container = container