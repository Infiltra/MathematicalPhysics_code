from manim import Create, Rectangle, Scene, Text
class TensorProductRep(Scene):
    def construct(self):
        rectangles = [Rectangle(width=1.2, height=1.2).shift([-1.5 + i * 1.5, 0, 0]) for i in range(4)]
        self.play(*[Create(rectangle) for rectangle in rectangles], Create(Text("dimensions multiply under tensor products").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)
