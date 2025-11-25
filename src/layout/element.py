
from abc import abstractmethod
from rgbmatrix import graphics, color


class Element():
    def __init__(self, allow_scaling: bool = None):
        if allow_scaling is not None:
            self._allow_scaling = allow_scaling
        else:
            self._allow_scaling = True

        self._background_color: str = None
        self._foreground_color: str = None
        self._x = 0
        self._y = 0
        self._height = 0
        self._width = 0

    @property
    def allow_scaling(self) -> bool:
        return self._allow_scaling
    
    @allow_scaling.setter
    def allow_scaling(self, value: bool):
        self._allow_scaling = value

    @property
    def background_color(self) -> graphics.Color:
        return self._background_color
    
    @background_color.setter
    def background_color(self, value: Color):
        self.background_color = value
    
    @property
    def foreground_color(self) -> graphics.Color:
        return self._foreground_color
    
    @foreground_color.setter
    def foreground_color(self, value: Color):
        self.foreground_color = value
    
    @property
    def x(self) -> int:
        return self._x
    
    @property
    def y(self) -> int:
        return self._y
    
    @property
    def height(self) -> int:
        return self._height
    
    @property
    def width(self) -> int:
        return self._width

    @abstractmethod
    def determine_size(self):
        pass






