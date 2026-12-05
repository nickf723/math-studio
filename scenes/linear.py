from manimlib import *
import numpy as np

class TransformingSpace(Scene):
    def construct(self):
        plane = NumberPlane()
        original = plane.copy().set_opacity(.2)
        i = Arrow(ORIGIN,RIGHT,buff=0,color=GREEN)
        j = Arrow(ORIGIN,UP,buff=0,color=PINK)
        title = Text("Transforming space").scale(.7).to_edge(UP)
        self.add(original)
        self.play(ShowCreation(plane),GrowArrow(i),GrowArrow(j),Write(title))
        matrix = np.array([[1,.65,0],[0,1.35,0],[0,0,1]])
        self.play(*[ApplyMatrix(matrix,obj) for obj in [plane,i,j]],run_time=4)
        self.wait(2)
