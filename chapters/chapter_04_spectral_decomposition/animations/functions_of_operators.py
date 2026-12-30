from manim import Create, MathTex, NumberPlane, Scene


class FunctionsOfOperators(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.3})
        self.play(Create(plane))
        self.play(plane.animate.apply_matrix([[2, 0], [0, 0.5]]))
        self.play(Create(MathTex("f(A)=\\sum_i f(\\lambda_i)P_i")))
        self.wait(2)

