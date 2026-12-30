from manim import Create, NumberPlane, Scene


class ChangeOfBasis(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.apply_matrix([[1, 1], [1, -1]]))
        self.play(plane.animate.apply_matrix([[0.5, 0.5], [0.5, -0.5]]))
        self.wait(2)

