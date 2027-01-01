from manim import BLUE, Create, MathTex, NumberPlane, Scene, Text


class BesselAsymptotics(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        title = Text("Asymptotic Bessel behavior").scale(0.55).to_edge([0, 1, 0])
        equation = Text("J_n(z)~sqrt(2/(pi z)) cos(z-n pi/2-pi/4)").scale(0.55)
        self.play(Create(plane), Create(title), Create(equation))
        self.wait(2)

