'src/core/trajectory.py'

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes


class Trajectory:

    def __init__(self, t_init:float, x_init:float):
        self.x: list[float] = []
        self.t: list[float] = []

        self.x.append(x_init)
        self.t.append(t_init)

    def __repr__(self) -> str:
        return (
            f"Trajectory("
            f"points={len(self.t)}, "
            f"t=[{self.t[0]}, {self.t[-1]}]"
            f")"
        )

    def update(self, x_new:float, t_new:float):
        self.x.append(x_new)
        self.t.append(t_new)

    def plot(
        self,
        t_start: float | None = None, t_end: float | None = None, 
        figsize: tuple[float, float] = (8, 5), title: str | None = None, show: bool = True
    ) -> tuple[Figure, Axes]:

        if t_start is None:
            t_start = self.t[0]

        if t_end is None:
            t_end = self.t[-1]

        filtered_t: list[float] = []
        filtered_x: list[float] = []

        for t, x in zip(self.t, self.x):

            if t_start <= t <= t_end:
                filtered_t.append(t)
                filtered_x.append(x)

        fig, ax = plt.subplots(figsize=figsize)

        ax.plot(filtered_t, filtered_x)

        ax.set_xlabel('time: t')
        ax.set_ylabel('x(t)')

        if title is not None:
            ax.set_title(title)

        ax.grid(True)

        if show:
            plt.show()

        return fig, ax
