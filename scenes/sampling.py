from manimlib import *
import numpy as np

class SamplingDistribution(Scene):
    def construct(self):
        rng = np.random.default_rng(42)
        p = np.array([.35,.25,.17,.10,.06,.04,.03])
        values = np.arange(1,8)
        mu = np.dot(values,p)
        title = Text("From population to sample means").scale(.75).to_edge(UP)
        self.play(Write(title))
        axes = Axes(x_range=(0,8,1), y_range=(0,.4,.1), width=10,height=2)
        axes.shift(UP*.75)
        bars = VGroup(*[Rectangle(width=.65,height=5*q,stroke_width=0,fill_color=BLUE,fill_opacity=.9).move_to(axes.c2p(i,q/2)) for i,q in zip(values,p)])
        label = Text("Population").scale(.45).next_to(axes,LEFT)
        self.play(ShowCreation(axes),FadeIn(bars),FadeIn(label))
        lower = Axes(x_range=(0,8,1),y_range=(0,1,.25),width=10,height=2).shift(DOWN*2)
        lab = Text("Sample means").scale(.45).next_to(lower,LEFT)
        self.play(ShowCreation(lower),FadeIn(lab))
        means = rng.choice(values,size=(200,5),p=p).mean(axis=1)
        counter = {}
        dots = VGroup()
        for v in means:
            key = round(float(v),1)
            counter[key] = counter.get(key,0)+1
            dots.add(Dot(lower.c2p(key,counter[key]*.035),radius=.045,color=TEAL))
        self.play(LaggedStart(*[FadeIn(d,shift=DOWN*.1) for d in dots],lag_ratio=.025),run_time=6)
        marker = DashedLine(lower.c2p(mu,0),lower.c2p(mu,1),color=YELLOW)
        self.play(ShowCreation(marker))
        self.wait(2)
