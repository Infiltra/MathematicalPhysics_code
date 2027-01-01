from manim import Create, MathTex, NumberPlane, Scene

class MultivaluedFunctions(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-3, 3], background_line_style={"stroke_opacity": .25})
        self.play(Create(plane))
        self.play(plane.animate.apply_complex_function(lambda z: z**2))
        self.play(Create(MathTex(r"\\log z=\\ln|z|+i(\\arg z+2\\pi k)")))
        self.wait(2)

