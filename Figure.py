
import matplotlib.pyplot as plt

# from .Data import Data

class Figure:
    def __init__(self,
                Class,
                *data,
                title = None,
                # labels = None,
                # x_label = 'Distance [mm]',
                # y_label = 'Stress [MPa]'
                # label = 'Unassigned',
                # x_col = None,
                # y_col = None,
                # linestyle = 'solid',
                # marker = 'none',
                # alpha = 1,
                # sample_dictionary = None # Dictionary
                **kwargs
            ):
        self.data=[]
        for d in data:
            self.data.append(Class)
        # if labels == None:
        #     self.labels = ['unnassined'] * len(file_paths)
        self.title = title
        self.figure, self.axes = plt.subplots(**kwargs)
        # self.x_label = x_label
        # self.y_label = y_label
        # self.label = label
        # self.x_col = np.array(x_col)
        # self.y_col = np.array(y_col)
        # self.linestyle = linestyle
        # self.marker = marker
        # # self.color = color
        # self.alpha = alpha
        # self.sample_dictionary = sample_dictionary

    # def plot(self, figure=plt, alpha=1):
    #     plt.plot(self.x_col, self.y_col, label=self.label, linestyle=self.linestyle, marker=self.marker, markevery=(0, 4), alpha=alpha)
    # def max(self):
    #     return np.max(self.y_col)
    # def mean(self):
    #     return np.mean(self.y_col)
    # def standard_deviation(self):
    #     return np.std(self.y_col)
    # def area_under_the_curve(self, dx=0.1):
    #     return sci.integrate.simpson(self.y_col, dx=dx)
    # def stress_concentration_factor(self, nom):
    #     return np.max(self.y_col / nom)
    # def SCF(self, nom):
    #     return np.max(self.y_col / nom)
