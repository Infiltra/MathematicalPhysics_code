from manim import BLUE, Create, MathTex, NumberPlane, Scene


class ComplexMap(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        self.play(Create(plane))
        self.play(plane.animate.apply_complex_function(lambda z: z**2))
        self.play(Create(MathTex("z \\mapsto z^2")))
        self.wait(2)

