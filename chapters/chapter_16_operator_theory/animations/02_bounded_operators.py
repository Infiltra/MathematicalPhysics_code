from manim import Arrow, BLUE, Create, Line, Scene, Text, Write

class BoundedOperators(Scene):
    def construct(self):
        input_vector = Arrow([-2, -1, 0], [0, 1, 0], color=BLUE)
        output_vector = Arrow([0, 1, 0], [2, 2, 0], color=BLUE)
        self.play(Create(Line([-2, -1, 0], [2, 2, 0], color=BLUE)), Create(input_vector), Create(output_vector), Write(Text("||Au|| ≤ C||u||").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)
