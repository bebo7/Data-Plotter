import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import scipy as sci
from pathlib import Path

from .Graph import Graph
from .Data import Data
from .Figure import Figure

# plt.style.use([
#     'science',
#     'notebook',
#     'grid'
# ])

# print(plt.style.available)

markers = (
    # 'none' # Nothing
    '.' # Point
    , 's' # Square
    , 'D' # Diamond
    , '^' # Triangle up
    , 'v' # Triangle down
    , '<' # Triangle left
    , '>' # Triangle right
    , 'd' # Thin diamond
    , 'o' # Circle
    , 'x' # X
    , '+' # Plus
    , '1' # Chicken foot pointing down
    , '2' # Chicken foot pointing up
    , '3' # Chicken foot pointing left
    , '4' # Chicken foot pointing right
    , '8' # Octagon
    , 'p' # Pentagon
    , 'P' # Plus (thick)
    , '*' # Star
    , 'h' # Hexagon 1
    , 'H' # Hexagon 2
    , 'X' # X (thick)
    , '|' # Vertical line
    , '_' # Horisontal line
    , ',' # Pixel
    # , 0
    # , 1
    # , 2
    # , 3
    # , 4
    # , 5
    # , 6
    # , 7
    # , 8
    # , 9
    # , 10
    # , 11
    # https://matplotlib.org/stable/api/markers_api.html
)

gray_tones = [
    'dimgray',
    'gray',
    'darkgray',
    'silver',
    'lightgray',
    'gainsboro'
]

red_tones = [
    'darkred',
    'maroon',
    'firebrick',
    'brown',
    'indianred',
    'lightcoral'
    # 'red',
    # 'crimson'
]

light_red_tones = [
    'mistyrose',
    'salmon',
    'tomato',
    'darksalmon',
    'coral',
    'orangered',
    'lightsalmon'
]

blue_purple_tones = [
    'midnightblue',
    'navy',
    'darkblue',
    'mediumblue',
    # 'blue',
    'slateblue',
    'darkslateblue',
    'mediumslateblue',
    'mediumpurple',
    'rebeccapurple',
    'blueviolet',
    'indigo',
    'darkorchid',
    'darkviolet',
    'mediumorchid'
]

green_tones = [
    (0.0, 0.15, 0.0),
    (0.0, 0.25, 0.0),
    (0.0, 0.35, 0.0),
    (0.0, 0.45, 0.0),
    (0.0, 0.55, 0.0),
    (0.0, 0.65, 0.0),
    (0.0, 0.75, 0.0),
    (0.1, 0.8, 0.1),
    (0.2, 0.85, 0.2),
    (0.35, 0.9, 0.35),
    (0.5, 0.95, 0.5),
    (0.65, 1.0, 0.65),
    (0.75, 1.0, 0.75),
    (0.85, 1.0, 0.85),
    (0.9, 1.0, 0.9)
]

red_tones = [
    (0.15, 0.0, 0.0),
    (0.25, 0.0, 0.0),
    (0.35, 0.0, 0.0),
    (0.45, 0.0, 0.0),
    (0.55, 0.0, 0.0),
    (0.65, 0.0, 0.0),
    (0.75, 0.05, 0.05),
    (0.8, 0.1, 0.1),
    (0.85, 0.2, 0.2),
    (0.9, 0.35, 0.35),
    (0.95, 0.5, 0.5),
    (1.0, 0.65, 0.65),
    (1.0, 0.75, 0.75),
    (1.0, 0.85, 0.85),
    (1.0, 0.9, 0.9)
]

blue_tones = [
#     (0.0, 0.0, 0.15),
#     (0.0, 0.0, 0.25),
#     (0.0, 0.0, 0.35),
#     (0.0, 0.0, 0.45),
#     (0.0, 0.0, 0.55),
#     (0.0, 0.0, 0.65),
#     (0.05, 0.05, 0.75),
#     (0.1, 0.1, 0.8),
#     (0.2, 0.2, 0.85),
#     (0.35, 0.35, 0.9),
#     (0.5, 0.5, 0.95),
#     (0.65, 0.65, 1.0),
#     (0.75, 0.75, 1.0),
#     (0.85, 0.85, 1.0),
#     (0.9, 0.9, 1.0)
# ]
# blues_20 = [
    (0.00, 0.00, 0.12),
    (0.00, 0.00, 0.18),
    (0.00, 0.00, 0.24),
    (0.00, 0.00, 0.30),
    (0.00, 0.00, 0.36),
    (0.00, 0.00, 0.42),
    (0.00, 0.00, 0.48),
    (0.02, 0.02, 0.55),
    (0.05, 0.05, 0.62),
    (0.10, 0.10, 0.70),
    (0.18, 0.18, 0.76),
    (0.28, 0.28, 0.82),
    (0.38, 0.38, 0.87),
    (0.50, 0.50, 0.92),
    (0.62, 0.62, 0.96),
    (0.72, 0.72, 1.00),
    (0.80, 0.80, 1.00),
    (0.87, 0.87, 1.00),
    (0.93, 0.93, 1.00),
    (0.97, 0.97, 1.00)
]


orange_tones = [
    (0.2, 0.08, 0.0),
    (0.3, 0.1, 0.0),
    (0.4, 0.12, 0.0),
    (0.5, 0.15, 0.0),
    (0.6, 0.18, 0.0),
    (0.7, 0.25, 0.0),
    (0.8, 0.35, 0.0),
    (0.85, 0.4, 0.05),
    (0.9, 0.45, 0.1),
    (0.95, 0.55, 0.2),
    (1.0, 0.65, 0.3),
    (1.0, 0.75, 0.45),
    (1.0, 0.85, 0.6),
    (1.0, 0.9, 0.7),
    (1.0, 0.95, 0.8)
]



# [
#     (0.90, 1.00, 0.90),
#     (0.80, 0.97, 0.80),
#     (0.70, 0.94, 0.70),
#     (0.60, 0.91, 0.60),
#     (0.50, 0.88, 0.50),
#     (0.40, 0.85, 0.40),
#     (0.30, 0.82, 0.30),
#     (0.20, 0.79, 0.20),
#     (0.15, 0.70, 0.15),
#     (0.10, 0.62, 0.10),
#     (0.08, 0.54, 0.08),
#     (0.06, 0.46, 0.06),
#     (0.04, 0.38, 0.04),
#     (0.03, 0.30, 0.03),
#     (0.02, 0.22, 0.02)
# ]

# files = []

# class Graph:
#     def __init__(self,
#                 label = 'Unassigned',
#                 x_col = None,
#                 y_col = None,
#                 linestyle = 'solid',
#                 marker = 'none',
#                 alpha = 1,
#                 sample_dictionary = None # Dictionary
#                 # , **kwargs
#             ):
#         self.label = label
#         self.x_col = np.array(x_col)
#         self.y_col = np.array(y_col)
#         self.linestyle = linestyle
#         self.marker = marker
#         # self.color = color
#         self.alpha = alpha
#         self.sample_dictionary = sample_dictionary

#     def plot(self, figure=plt, alpha=1):
#         plt.plot(self.x_col, self.y_col, label=self.label, linestyle=self.linestyle, marker=self.marker, markevery=(0, 4), alpha=alpha)
#     def max(self):
#         return np.max(self.y_col)
#     def mean(self):
#         return np.mean(self.y_col)
#     def standard_deviation(self):
#         return np.std(self.y_col)
#     def area_under_the_curve(self, dx=0.1):
#         return sci.integrate.simpson(self.y_col, dx=dx)
#     def stress_concentration_factor(self, nom):
#         return np.max(self.y_col / nom)
#     def SCF(self, nom):
#         return np.max(self.y_col / nom)

def y_axis(y_col, *args):
    return y_col

def scf(y_col, *args, **kwargs):
    # y_col = [0]
    # nom = 1
    # for key_word, value in kwargs.items():
    #     # if key_word == 'y_col': y_col=value
    #     if key_word == 'nom': nom=value
    return np.max(y_col) / args[0]


def simpson(y_col, *args, **kwargs):
    return sci.integrate.simpson(y_col, dx=args[0])


def print_latex_table(labels, *args, indexes=None, round_to=3):
    fmt='{:.3f}'
    if indexes is None:
        indexes = range(len(labels))

    for i in indexes:
        # if 0 <= i < len(inde):
            # Format each column value
        cols = [fmt.format(a[i]) if isinstance(a[i], (int, float)) else str(a[i]) for a in args]
        row = '\t' + labels[i] + ' & ' + ' & '.join(cols) + r' \\'
        print(row)
        # else:
            # print(f'{args} is not a valid index. Must be between 0 and {len(args) - 1}')
    # for arg in args:
    #     print(arg)


# def divide_max(a, b, index):
#     a = np.max(a)
#     b = np.max(b[index])
#     return a/b
    # return np.max(a)/np.max(b)

def calculate(columns, operator, *args):
        result = []
        for index, c in enumerate(columns):
            result.append(operator(c, *args))
        return result


# def print_latex_table(labels, *args, indexes=False, format='', round_to=3):
#     if indexes == False: indexes = list(range(len(self.graphs)))

#     # print(f'{operation.__name__} of {self.title}')

#     # print(f'\tSample & {operation.__name__} \\\ \hline')
#     for i in indexes:
#         if 0 <= i < len(labels):
#             args
#             row = labels[i] + ' & '.join(args[][i])
#             # print(f'\t{self.graphs[i].label} & {np.round(operation(self.graphs[i].y_col, *args), round_to)} \\\ ')
#         else:
#             # print(f'{i} is not a valid index. Must be between 0 and {len(self.graphs)-1}')
#             print(f'{i} is not a valid index. Must be between {-len(self.graphs)} and {len(self.graphs)-1}')
#     # if indexes == False:
#     #     for graph in self.graphs:
#     #         print(graph.label, '\t', operation(graph.y_col, *args))
#     # else:
#     #     for i in indexes:
#     #         if 0 <= i < len(self.graphs):
#     #             print(self.graphs[i].label, '\t', operation(self.graphs[i].y_col, *args))
#     #         else:
#     #             # print(f'{i} is not a valid index. Must be between 0 and {len(self.graphs)-1}')
#     #             print(f'{i} is not a valid index. Must be between {-len(self.graphs)} and {len(self.graphs)-1}')
#     # print('')
