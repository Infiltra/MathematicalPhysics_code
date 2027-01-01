from manim import BLUE, Create, MathTex, NumberPlane, Scene, Text


class DefinitionsExamples(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        title = Text("Definitions and examples").scale(0.48).to_edge([0, 1, 0])
        equation = Text("rho(g h)=rho(g)rho(h)").scale(0.55)
        self.play(Create(plane), Create(title), Create(equation))
        self.wait(2)

