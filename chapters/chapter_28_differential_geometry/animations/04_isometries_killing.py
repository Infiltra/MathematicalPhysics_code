from manim import Circle, Create, Dot, Rotate, Scene, Text
class IsometriesKilling(Scene):
    def construct(self):
        circle = Circle(radius=1.5)
        point = Dot([1.5, 0, 0], color='#ff0000')
        self.play(Create(circle), Create(point), Create(Text("Killing flow preserves the metric").scale(0.45).to_edge([0, 1, 0])))
        self.play(Rotate(point, angle=1.5))
        self.wait(2)
