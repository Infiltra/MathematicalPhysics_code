from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class FourierTransform(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-1, 3], background_line_style={"stroke_opacity": 0.25})
        signal = axes.plot(lambda x: __import__('math').sin(3*x)+0.5*__import__('math').sin(6*x), x_range=[-2.5, 2.5], color=BLUE)
        spectrum = axes.plot(lambda x: 2*__import__('math').exp(-((x-1.2)/0.2)**2), x_range=[-2.5, 2.5], color=GREEN).shift([0, 1, 0])
        self.play(Create(axes), Create(signal), Create(spectrum), Create(MathTex("\\hat f(k)")))
        self.wait(2)

