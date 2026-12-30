from manim import BLUE, Create, Dot, NumberPlane, Scene


class SequenceConvergence(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[0, 8], y_range=[-1, 2], background_line_style={"stroke_opacity": 0.25})
        self.play(Create(plane))
        for n in range(1, 9):
            self.play(Create(Dot([n / 2, 1 / n, 0], color=BLUE)), run_time=0.15)
        self.wait(2)

