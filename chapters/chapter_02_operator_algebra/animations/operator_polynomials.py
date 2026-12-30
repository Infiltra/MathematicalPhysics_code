from manim import Create, MathTex, NumberPlane, Scene


class OperatorPolynomials(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.rotate(0.8), plane.animate.rotate(0.8))
        self.play(Create(MathTex("p(T)=a_0I+a_1T+a_2T^2")))
        self.wait(2)

