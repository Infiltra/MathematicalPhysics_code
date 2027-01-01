import numpy as np
from manim import ThreeDScene, Sphere, Create, BLUE, Text
class DifferentiableManifolds(ThreeDScene):
    def construct(self):
        sphere = Sphere(radius=2, resolution=(16, 32), color=BLUE)
        self.play(Create(sphere), Create(Text("sphere: a two-dimensional manifold").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)
