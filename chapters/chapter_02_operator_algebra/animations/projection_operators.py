from manim import BLUE, GREEN, Create, NumberPlane, Scene, Arrow, ORIGIN


class ProjectionOperators(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-2, 5], y_range=[-2, 4], background_line_style={"stroke_opacity": 0.3})
        vector = Arrow(ORIGIN, [3, 2, 0], buff=0, color=BLUE)
        projected = Arrow(ORIGIN, [2.4, 0.6, 0], buff=0, color=GREEN)
        self.play(Create(plane), Create(vector), Create(projected))
        self.wait(2)

