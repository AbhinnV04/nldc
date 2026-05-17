'src/integrators/euler_1d.py'

from __future__ import annotations

from typing import Callable
import warnings
import math 

from src.core.trajectory import Trajectory

class EulerSolver1D:
    def __init__(self, f:Callable[[float, float], float], x0:float, t0:float, tf:float, dt:float) -> None:
        # input params
        self.f: Callable[[float, float], float] = f
        
        self.x0: float = x0
        
        self.t0: float = t0
        self.tf: float = tf 
        if tf <= t0:
            raise ValueError('tf must be greater than t0')
        
        self.dt: float = dt 
        if dt <=0:
            raise ValueError('dt must be positive')

        # derived params
        steps: float = (tf-t0)/dt

        if not math.isclose(steps, round(steps)):
            warnings.warn("dt does not evenly divide the interval; final time may not equal tf")

        self.n: int = round(steps) 

    
    def solve(self) -> Trajectory:
        
        history = Trajectory(x_init=self.x0, t_init=self.t0)
        
        x = self.x0
        t = self.t0
        
        for step in range(self.n):
            x = x + self.dt * self.f(x=x,t=t)
            t = self.t0 + (step + 1) * self.dt
            history.update(x_new=x, t_new=t)

        return history
