from manim import Create, MathTex, NumberPlane, Scene


class HermitianUnitary(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.apply_matrix([[0, -1], [1, 0]]))
        self.play(Create(MathTex("U^\\dagger U=I")))
        self.wait(2)

