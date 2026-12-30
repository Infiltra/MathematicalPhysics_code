from manim import BLUE, Create, MathTex, NumberPlane, Scene, ValueTracker, always_redraw


class DeltaSequence(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-4, 4], y_range=[-1, 6], background_line_style={"stroke_opacity": 0.25})
        width = ValueTracker(0.8)
        curve = always_redraw(lambda: axes.plot(lambda x: 1 / (width.get_value() * 1.772) * __import__('math').exp(-(x / width.get_value()) ** 2), x_range=[-3.5, 3.5], color=BLUE))
        label = MathTex("\\delta_\\epsilon(x) \\to \\delta(x)")
        self.add(axes, curve, label)
        self.play(width.animate.set_value(0.15), run_time=3)
        self.wait(2)

