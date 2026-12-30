from manim import BLUE, Create, MathTex, Scene, Square


class TraceSimilarity(Scene):
    def construct(self):
        square = Square(side_length=2, color=BLUE)
        label = MathTex("\\mathrm{tr}(S^{-1}AS)=\\mathrm{tr}(A)")
        self.play(Create(square), Create(label))
        self.wait(2)

