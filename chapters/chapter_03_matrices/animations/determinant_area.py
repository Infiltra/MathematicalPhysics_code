from manim import BLUE, GREEN, Create, Polygon, Scene, Transform


class DeterminantArea(Scene):
    def construct(self):
        square = Polygon([-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0], color=BLUE)
        transformed = square.copy().apply_matrix([[1.5, 0.5], [0.2, 1.2]])
        self.play(Create(square))
        self.play(Transform(square, transformed.set_color(GREEN)))
        self.wait(2)

