from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class LegendreOrthogonality(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-2, 2], background_line_style={"stroke_opacity": 0.25})
        p1 = axes.plot(lambda x: x, x_range=[-2, 2], color=BLUE)
        p2 = axes.plot(lambda x: 0.5*(3*x*x-1), x_range=[-1.2, 1.2], color=GREEN)
        self.play(Create(axes), Create(p1), Create(p2), Create(MathTex("\\int_{-1}^{1}P_mP_n dx=0\\quad(m\\ne n)")))
        self.wait(2)

