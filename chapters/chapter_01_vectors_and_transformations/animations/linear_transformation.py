from manim import Create, MathTex, NumberPlane, Scene, BLUE, GREEN, RIGHT


class LinearTransformation(Scene):
    def construct(self):
        source = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.4})
        vector = source.get_vector([1, 1.5], color=BLUE)
        label = MathTex("v").next_to(vector.get_end(), RIGHT)

        self.play(Create(source), Create(vector), Create(label))
        self.wait(1)
        self.play(source.animate.apply_matrix([[1.2, 0.6], [-0.2, 1.1]]), vector.animate.apply_matrix([[1.2, 0.6], [-0.2, 1.1]]))
        label.next_to(vector.get_end(), RIGHT)
        self.play(label.animate.set_color(GREEN))
        self.wait(2)

