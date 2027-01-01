from manim import Circle, Create, Dot, Rotate, Scene, Text
class SymplecticGeometry(Scene):
    def construct(self):
        orbit = Circle(radius=1.5)
        point = Dot([1.5, 0, 0], color='#ff0000')
        self.play(Create(orbit), Create(point), Create(Text("Hamiltonian flow preserves phase-space area").scale(0.4).to_edge([0, 1, 0])))
        self.play(Rotate(point, angle=2.0))
        self.wait(2)
