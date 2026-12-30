from manim import BLUE, GREEN, Create, NumberPlane, Scene, Arrow, ORIGIN


class OrthonormalBasis(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        first = Arrow(ORIGIN, [2, 1, 0], buff=0, color=BLUE)
        second = Arrow(ORIGIN, [-1, 2, 0], buff=0, color=GREEN)
        self.play(Create(plane), Create(first), Create(second))
        self.wait(2)

