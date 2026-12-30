from manim import Create, MathTex, NumberPlane, Scene


class PolarDecomposition(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.apply_matrix([[1.5, 0], [0, 0.7]]))
        self.play(plane.animate.rotate(0.5), Create(MathTex("A=QH")))
        self.wait(2)

