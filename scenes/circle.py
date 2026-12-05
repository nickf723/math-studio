from manimlib import *
import numpy as np

class CircleToWave(Scene):
    def construct(self):
        a = ValueTracker(.001)
        circle = Circle(radius=1.5,color=BLUE).shift(LEFT*4)
        center = circle.get_center()
        axes = Axes(x_range=(0,TAU,PI/2),y_range=(-1,1,.5),width=6,height=3).shift(RIGHT*2)
        radius = always_redraw(lambda: Line(center,center+1.5*np.array([np.cos(a.get_value()),np.sin(a.get_value()),0]),color=YELLOW))
        point = always_redraw(lambda: Dot(radius.get_end(),color=YELLOW))
        wave = always_redraw(lambda: axes.get_graph(np.sin,x_range=(0,max(.001,a.get_value())),color=PINK))
        connector = always_redraw(lambda: DashedLine(point.get_center(),axes.c2p(a.get_value(),np.sin(a.get_value())),color=GREY))
        self.play(Write(Text("From circle to wave").scale(.7).to_edge(UP)),ShowCreation(circle),ShowCreation(axes))
        self.add(radius,point,wave,connector)
        self.play(a.animate.set_value(TAU),run_time=8,rate_func=linear)
        self.wait(2)
