from enum import Enum, auto

class ConstraintType(Enum):

    # Use to position two elements together at the same X position
    SameLeft = auto(),
    SameRight = auto(),

    # Use to position two elements together with the same Center X position
    SameCenterX = auto(),

    # Use to position an element's right edge to another element's left edge
    ToLeftOf = auto(),

    # Use to position an element's left edge to another element's right edge
    ToRightOf = auto(),

    # Use to position two elements together at the same Y position
    SameTop = auto(),
    SameBottom = auto(),

    # Use to position an element's bottom edge to another element's top edge
    Above = auto(),
    # Use to position an element's top edge to another element's bottom edge
    Below = auto(),

    # Use to position an element's left edge to a container's left edge
    AtLeftOf = auto(),
    # Use to position an element's right edge to a container's right edge
    AtRightOf = auto(),

    # Use to position an element's top edge to a container's top edge
    AtTopOf = auto(),
    # Use to position an element's bottom edge to a container's bottom edge
    AtBottomOf = auto(),

    # Use to position two elements together with the same Center Y position
    SameCenterY = auto()
