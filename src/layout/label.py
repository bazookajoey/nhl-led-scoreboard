from layout.element import Element

from RGBMatrix import RGBLedFont

class Label(Element):

    def __init__(self, text: str = None, allow_scaling: bool = None):
        super().__init__(allow_scaling)
        self._text = text
        font = RGBLedFont("../../../fonts/7x13.bdf")

    @property
    def text(self) -> str:
        return self._text

    @text.setter
    def text(self, value: str):
        self.text = value

    def determine_size(self):
        print(f"hello label")