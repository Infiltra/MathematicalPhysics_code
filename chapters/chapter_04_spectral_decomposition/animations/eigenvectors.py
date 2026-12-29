from manim import BLUE, GREEN, Arrow, Create, MathTex, NumberPlane, Scene, ORIGIN, RIGHT


class Eigenvectors(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        vector = Arrow(ORIGIN, [1, 1, 0], buff=0, color=BLUE)
        eigenvector = Arrow(ORIGIN, [1, 0, 0], buff=0, color=GREEN)
        label = MathTex("Av=\\lambda v").to_edge(RIGHT)
        self.add(plane)
        self.play(Create(vector), Create(eigenvector))
        self.play(vector.animate.apply_matrix([[2, 0], [0, 1]]), eigenvector.animate.apply_matrix([[2, 0], [0, 1]]))
        self.play(Create(label))
        self.wait(2)

