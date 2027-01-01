from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene, Arrow, ORIGIN

class L2Eigenvalues(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-2, 2], background_line_style={"stroke_opacity": .25})
        arrows = [Arrow(ORIGIN, [1+l*.45, 0, 0], buff=0, color=BLUE if l % 2 == 0 else GREEN) for l in range(5)]
        self.play(Create(plane), *[Create(a) for a in arrows], Create(MathTex(r"L^2Y_{lm}=l(l+1)Y_{lm}")))
        self.wait(2)

