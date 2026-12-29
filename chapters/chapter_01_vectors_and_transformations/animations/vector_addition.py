from manim import Arrow, Create, MathTex, NumberPlane, Scene, VGroup, ORIGIN, BLUE, ORANGE, GREEN, LEFT, RIGHT


class VectorAddition(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 5], y_range=[-3, 5], background_line_style={"stroke_opacity": 0.35})
        self.add(plane)

        a = Arrow(ORIGIN, [2, 1, 0], buff=0, color=BLUE)
        b = Arrow(ORIGIN, [1, 2, 0], buff=0, color=ORANGE)
        b_shifted = Arrow([2, 1, 0], [3, 3, 0], buff=0, color=ORANGE)
        total = Arrow(ORIGIN, [3, 3, 0], buff=0, color=GREEN)
        labels = VGroup(MathTex("a"), MathTex("b"), MathTex("a+b"))
        labels[0].next_to(a.get_end(), RIGHT)
        labels[1].next_to(b.get_end(), LEFT)
        labels[2].next_to(total.get_end(), RIGHT)

        self.play(Create(a), Create(b))
        self.play(Create(b_shifted))
        self.play(Create(total), labels[0].animate.set_opacity(0.6), labels[1].animate.set_opacity(0.6))
        self.play(Create(labels[2]))
        self.wait(2)

