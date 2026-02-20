
import matplotlib.pyplot as plt
import numpy as np
import scipy as sci

class Graph:
    def __init__(self,
                label = 'Unassigned',
                x_col = None,
                y_col = None,
                linestyle = 'solid',
                marker = 'none',
                color = False,
                alpha = 1,
                sample_dictionary = None # Dictionary
                # , **plot_kwargs
            ):
        self.label = label
        self.x_col = np.array(x_col)
        self.y_col = np.array(y_col)
        self.linestyle = linestyle
        self.marker = marker
        self.color = color
        self.alpha = alpha
        self.sample_dictionary = sample_dictionary
        # self.plot_kwargs = **
        self.x_norm = np.array(x_col)/x_col[-1]

    def plot(self, axes=plt, alpha=1, normalised=False, x_transformation=1, y_transformation=1, **kwargs):
        plot_kwargs = {
            "label": self.label,
            "linestyle": self.linestyle,
            "marker": self.marker,
            "markevery": (0, 4),
            "alpha": alpha,
            'markeredgecolor': 'black',   # Color of the marker's border
            'markeredgewidth': 0.5,
            **kwargs  # this will override duplicates
        }
        if not (self.color==False):
            plot_kwargs = dict({'color': self.color}, **plot_kwargs)
            # plot_kwargs = temp
        if normalised==False: axes.plot(self.x_col*x_transformation, self.y_col*y_transformation, **plot_kwargs)
        elif normalised==True: axes.plot(self.x_norm*x_transformation, self.y_col*y_transformation, **plot_kwargs)

    def starting(self):
        return self.y_col[0]
    def max_y(self):
        return np.max(self.y_col)
    def max(self, normalised=True): # Change it to give x andy y
        first_index = np.where(self.y_col == self.max_y())[0][0]
        if normalised:
            return [self.x_norm[first_index], self.max_y()]
        else:
            return [self.x_col[first_index], self.max_y()]
    def mean(self):
        return np.mean(self.y_col)
    def standard_deviation(self):
        return np.std(self.y_col)
    def area_under_the_curve(self, dx=0.1):
        return sci.integrate.simpson(self.y_col, dx=dx)
    def stress_concentration_factor(self, nom):
        return np.max(self.y_col / nom)
    def SCF(self, nom):
        return np.max(self.y_col / nom)
