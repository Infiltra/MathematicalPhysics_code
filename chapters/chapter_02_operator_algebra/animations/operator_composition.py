from manim import BLUE, GREEN, ORANGE, Arrow, Create, MathTex, NumberPlane, Scene, ORIGIN, RIGHT


class OperatorComposition(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 4], y_range=[-3, 4], background_line_style={"stroke_opacity": 0.3})
        vector = Arrow(ORIGIN, [1, 1, 0], buff=0, color=BLUE)
        label = MathTex("v").next_to(vector.get_end(), RIGHT)
        self.add(plane)
        self.play(Create(vector), Create(label))
        self.play(vector.animate.rotate(1.5708), label.animate.rotate(1.5708))
        self.play(vector.animate.stretch(2.0, 0), label.animate.shift([1, 0, 0]))
        self.play(vector.animate.set_color(GREEN), label.animate.set_color(ORANGE))
        self.wait(2)

