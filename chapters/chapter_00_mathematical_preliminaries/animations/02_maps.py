from manim import BLUE, Create, MathTex, NumberPlane, Scene, Text


class Maps(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        title = Text("Maps, images, and composition").scale(0.55).to_edge([0, 1, 0])
        equation = MathTex(r"g=f o f")
        self.play(Create(plane), Create(title), Create(equation))
        self.wait(2)

