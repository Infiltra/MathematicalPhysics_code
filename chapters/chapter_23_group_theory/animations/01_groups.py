import numpy as np
from manim import BLUE, Create, Dot, Line, Scene, Text
class Groups(Scene):
    def construct(self):
        points = [Dot([np.cos(k * np.pi / 2), np.sin(k * np.pi / 2), 0], color=BLUE) for k in range(4)]
        self.play(*[Create(point) for point in points], Create(Line(points[0].get_center(), points[1].get_center())), Create(Text("rotations of a square form C₄").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)
