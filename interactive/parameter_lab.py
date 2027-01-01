"""Interactive wave-mode lab using only Matplotlib widgets."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider


def main() -> None:
    x = np.linspace(0, np.pi, 800)
    figure, axis = plt.subplots(figsize=(8, 4))
    figure.subplots_adjust(bottom=0.28)
    speed_axis = figure.add_axes([0.18, 0.13, 0.65, 0.03])
    time_axis = figure.add_axes([0.18, 0.08, 0.65, 0.03])
    amplitude_axis = figure.add_axes([0.18, 0.03, 0.65, 0.03])
    speed = Slider(speed_axis, "speed", 0.1, 3.0, valinit=1.0)
    time = Slider(time_axis, "time", 0.0, 3.0, valinit=0.0)
    amplitude = Slider(amplitude_axis, "mode 2", -1.0, 1.0, valinit=0.35)

    def field():
        return np.sin(x) * np.cos(speed.val * time.val) + amplitude.val * np.sin(2 * x) * np.cos(2 * speed.val * time.val)

    (line,) = axis.plot(x, field())
    axis.set(xlim=(0, np.pi), ylim=(-1.5, 1.5), title="Two-mode wave equation")

    def update(_):
        line.set_ydata(field())
        figure.canvas.draw_idle()

    speed.on_changed(update)
    time.on_changed(update)
    amplitude.on_changed(update)
    plt.show()


if __name__ == "__main__":
    main()
