from manim import BLUE, Create, MathTex, NumberPlane, Scene, Text


class GeneralRelativity(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        title = Text("General theory of relativity").scale(0.48).to_edge([0, 1, 0])
        equation = Text("G_mu nu=8 pi T_mu nu").scale(0.55)
        self.play(Create(plane), Create(title), Create(equation))
        self.wait(2)

