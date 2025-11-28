



from layout.constraint import Constraint
from layout.constraint_type import ConstraintType
from layout.container import Container

from RGBMatrix import graphics, RGBMatrix, RGBMatrixOptions
from layout.label import Label
from layout.view import View

class MatrixEngine():
    def __init__(self):
        self.rows = 32
        self.cols = 64
        self.options = RGBMatrixOptions()

        self.matrix = RGBMatrix(options = options)

    def draw_view(self, view: View):
        canvas = self.matrix.CreateFrameCanvas()
        
        text_canvas = self.matrix.CreateFrameCanvas()
        
        self.determine_view_control_sizes(view.container, text_canvas, 1)
        self.determine_constraints(view.container)

        self.draw_view_on_canvas(view.container, canvas)




        self.matrix.SwapOnVSync(canvas)

    def draw_view_on_canvas(self, container: Container, canvas: RGBLedCanvas):
        for control in container._inner_controls:
            if control is Container:
                self.draw_view_on_canvas(control, canvas)
            elif control is Label:
                canvas.draw_text()
            # elif control is Image

    def determine_constraints(self, container: Container):
        for constraint in container.constraints:

            first = constraint.first_control
            second = constraint.second_control

            if first is not container and first.is_container():
                self.determine_view_constraints(first)

            if second is not container and second.is_container():
                self.determine_view_constraints(second)

            ctype: ConstraintType = constraint.constraint_type
            offset = constraint.offset

            # Mimic C# switch statement
            if ctype == ConstraintType.SameLeft:
                first.x = second.x + offset

            elif ctype == ConstraintType.SameRight:
                first.x = (second.x + second.width) - first.width + offset

            elif ctype == ConstraintType.SameCenterX:
                center = (second.x + second.width) / 2
                first.x = center - (first.width / 2) + offset

            elif ctype == ConstraintType.ToLeftOf:
                first.x = second.x - first.width + offset

            elif ctype == ConstraintType.ToRightOf:
                first.x = second.x + second.width + offset

            elif ctype == ConstraintType.SameTop:
                first.y = second.y + offset

            elif ctype == ConstraintType.SameBottom:
                first.y = (second.y + second.height) - first.height + offset

            elif ctype == ConstraintType.Above:
                first.y = second.y - first.height + offset

            elif ctype == ConstraintType.Below:
                first.y = second.y + second.height + offset

            elif ctype == ConstraintType.AtLeftOf:
                first.x = second.x + offset

            elif ctype == ConstraintType.AtRightOf:
                first.x = second.x + second.width + offset

            elif ctype == ConstraintType.AtTopOf:
                first.y = second.y + offset

            elif ctype == ConstraintType.AtBottomOf:
                first.y = second.y + second.height + offset

            elif ctype == ConstraintType.SameCenterY:
                center = (second.y + second.height) / 2
                first.y = center - (first.height / 2) + offset

    # ----------------------------------------
    # Measure controls and apply scaling
    # ----------------------------------------
    def determine_view_control_sizes(self, container, text_canvas, scale):
        for control in container.get_controls():

            if control.is_label():
                control.scale_font(scale)
                color = graphics.Color(255, 255, 255)
                w = graphics.DrawText(text_canvas, control.font, 0, 0, color, control.text)
                control.width = w  # height comes from font

            elif control.is_image():
                if scale != 1:
                    control.width = round(control.width * scale)
                    control.height = round(control.height * scale)

            elif control.is_container():
                self.determine_view_control_sizes(control, text_canvas, scale)

