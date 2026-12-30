from manim import Create, MathTex, NumberPlane, Scene


class LinearTransformations(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.apply_matrix([[1.3, 0.5], [0.0, 0.8]]))
        self.play(Create(MathTex("T(v)=Av")))
        self.wait(2)

