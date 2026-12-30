from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene, Arrow, ORIGIN


class KernelAndRange(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        kernel = Arrow(ORIGIN, [2, -2, 0], buff=0, color=BLUE)
        image = Arrow(ORIGIN, [2, 0, 0], buff=0, color=GREEN)
        self.play(Create(plane), Create(kernel), Create(image))
        self.play(Create(MathTex("\\ker T \\quad \\mathrm{and} \\quad \\mathrm{range}(T)")))
        self.wait(2)

