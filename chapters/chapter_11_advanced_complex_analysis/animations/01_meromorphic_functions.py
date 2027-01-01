from manim import BLUE, RED, Circle, Create, Dot, MathTex, Scene

class MeromorphicFunctions(Scene):
    def construct(self):
        contour = Circle(radius=2, color=BLUE)
        poles = [Dot([0, 1, 0], color=RED), Dot([0, -1, 0], color=RED)]
        self.play(Create(contour), *[Create(p) for p in poles], Create(MathTex(r"f(z)=1/(z^2+1)")))
        self.wait(2)

