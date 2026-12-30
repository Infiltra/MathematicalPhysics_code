from manim import BLUE, Create, MathTex, NumberPlane, Scene, Text


class SturmLiouvilleProperties(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        title = Text("Properties of Sturm-Liouville systems").scale(0.55).to_edge([0, 1, 0])
        equation = MathTex(r"eigenfunctions are orthogonal").scale(0.8)
        self.play(Create(plane), Create(title), Create(equation))
        self.wait(2)

