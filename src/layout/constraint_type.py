from enum import Enum

class ConstraintType(Enum):

    # Use to position two elements together at the same X position
    SameLeft,
    SameRight,

    # Use to position two elements together with the same Center X position
    SameCenterX,

    # Use to position an element's right edge to another element's left edge
    ToLeftOf,

    # Use to position an element's left edge to another element's right edge
    ToRightOf,

    # Use to position two elements together at the same Y position
    SameTop,
    SameBottom,

    # Use to position an element's bottom edge to another element's top edge
    Above,
    # Use to position an element's top edge to another element's bottom edge
    Below,

    # Use to position an element's left edge to a container's left edge
    AtLeftOf,
    # Use to position an element's right edge to a container's right edge
    AtRightOf,

    # Use to position an element's top edge to a container's top edge
    AtTopOf,
    # Use to position an element's bottom edge to a container's bottom edge
    AtBottomOf,

    # Use to position two elements together with the same Center Y position
    SameCenterY
