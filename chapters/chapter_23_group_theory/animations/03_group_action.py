from manim import Circle, Create, Dot, Rotate, Scene, Text
class GroupAction(Scene):
    def construct(self):
        point = Dot([2, 0, 0])
        circle = Circle(radius=2)
        self.play(Create(circle), Create(point), Create(Text("C₄ acts on square vertices").scale(0.45).to_edge([0, 1, 0])))
        self.play(Rotate(point, angle=1.5708, about_point=[0, 0, 0]))
        self.wait(2)
