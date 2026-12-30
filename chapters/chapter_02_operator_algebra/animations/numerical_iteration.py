from manim import BLUE, Create, Dot, NumberPlane, Scene


class NumericalIteration(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 5], y_range=[-3, 5], background_line_style={"stroke_opacity": 0.3})
        point = Dot([4, 3, 0], color=BLUE)
        self.play(Create(plane), Create(point))
        self.play(point.animate.move_to([3.5, 1.5, 0]), run_time=0.6)
        self.play(point.animate.move_to([2.9, 0.75, 0]), run_time=0.6)
        self.play(point.animate.move_to([2.4, 0.35, 0]), run_time=0.6)
        self.wait(2)

