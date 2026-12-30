from manim import BLUE, GREEN, RED, Create, DashedLine, NumberPlane, Scene, Arrow, ORIGIN


class InnerProductProjection(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-2, 5], y_range=[-2, 4], background_line_style={"stroke_opacity": 0.3})
        vector = Arrow(ORIGIN, [3, 2, 0], buff=0, color=BLUE)
        projection = Arrow(ORIGIN, [2.4, 0.6, 0], buff=0, color=GREEN)
        residual = DashedLine(projection.get_end(), vector.get_end(), color=RED)
        self.play(Create(plane), Create(vector), Create(projection), Create(residual))
        self.wait(2)

