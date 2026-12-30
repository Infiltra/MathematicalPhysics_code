from manim import Create, MathTex, NumberPlane, Scene


class CauchyRiemann(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.25})
        self.play(Create(plane))
        self.play(plane.animate.apply_complex_function(lambda z: z**2))
        self.play(Create(MathTex("u_x=v_y,\\quad u_y=-v_x")))
        self.wait(2)

