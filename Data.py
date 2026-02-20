
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import scipy as sci
from pathlib import Path

# import tabulate as tab
# import rich


from .Graph import Graph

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
    , 0
    , 1
    , 2
    , 3
    , 4
    , 5
    , 6
    , 7
    , 8
    , 9
    , 10
    , 11
    # https://matplotlib.org/stable/api/markers_api.html
)

def create_dataframes(file_paths, folder=''):
    df = []
    for file in file_paths:

        # Resolve the first file path relative to this script’s folder
        base = Path(__file__).parent.parent
        csv_path = (base / folder / file).resolve()

        # Optional: check if file exists
        if not csv_path.exists():
            raise FileNotFoundError(f"Could not find file: {csv_path}")

        df.append(pd.read_csv(csv_path, sep=r"\s+", engine="python"))
    return df

def split_to_XY(dataframe):
    columns = list(dataframe)
    # print(columns)
    # print(dataframe[columns[0]].to_numpy())
    return dataframe[columns[0]].to_numpy(), dataframe[columns[1]].to_numpy()

def create_graphs(dataframes, labels, colors, markers, **plot_kwargs):
    graphs = []
    if labels == None:
        labels = [None] * len(dataframes)
    for index, df in enumerate(dataframes):
        x_col, y_col = split_to_XY(df)[0], split_to_XY(df)[1]
        if not colors:
            graphs.append(Graph(x_col=x_col, y_col=y_col, label=labels[index], marker=markers[index]))
        else:
            graphs.append(Graph(x_col=x_col, y_col=y_col, label=labels[index], color=colors[index], marker=markers[index],))
    return graphs

class Data:
    def __init__(self,
                file_paths,
                folder = '',
                labels = None,
                title = None,
                x_label = 'Distance [mm]',
                y_label = 'Stress [MPa]',
                colors = False,
                # linestyle = 'solid',
                markers = markers,
                **plot_kwargs
            ):
        self.file_paths = file_paths
        self.folder = folder
        # if labels == None:
        #     self.labels = ['unnassined'] * len(file_paths)
        self.title = title
        self.x_label = x_label
        self.y_label = y_label
        if not isinstance(colors, list): colors = [colors]*(len(file_paths))
        self.dataframes = create_dataframes(file_paths, folder)
        self.graphs = create_graphs(self.dataframes, labels, colors, markers, **plot_kwargs)
        # self.figure = plt.figure()
        # print_SCF(self.graphs, stress)
        # create_plot(graphs, title)
        # self.graphs = np.array([])
        
    
    def plot(self, axes=plt, normalised=False, x_transformation=1, y_transformation=1, grid=True, legend=True, legend_loc=None, indexes=False, show=False, xlim=False, ylim=False, zlim=False, **kwargs):
        # plot_data(self.graphs)
        if indexes == False:
            for graph in self.graphs: graph.plot(axes, normalised=normalised, x_transformation=x_transformation, y_transformation=y_transformation, **kwargs)
        else:
            for i in indexes:
                if -len(self.graphs) <= i < len(self.graphs):
                    self.graphs[i].plot(axes, normalised=normalised, x_transformation=x_transformation, y_transformation=y_transformation, **kwargs)
                else:
                    print(f'{i} is not a valid index. Must be between {-len(self.graphs)} and {len(self.graphs)-1}')
            # graph.plot(self.figure)
        if axes==plt:
            axes.title(self.title)
            axes.xlabel(self.x_label)
            axes.ylabel(self.y_label)
            axes.grid(grid, linestyle='--', linewidth=0.5)
            if legend: axes.legend(loc=legend_loc)
            if xlim != False: axes.xlim(xlim[0], xlim[1])
            if ylim != False: axes.ylim(ylim[0], ylim[1])
            # if zlim != False: axes.zlim(zlim[0], zlim[1])
        else:
            axes.set_title(self.title)
            axes.set_xlabel(self.x_label)
            axes.set_ylabel(self.y_label)
            axes.grid(grid, linestyle='--', linewidth=0.5)
            if legend: axes.legend(loc=legend_loc)
            if xlim != False: axes.set_xlim(xlim[0], xlim[1])
            if ylim != False: axes.set_ylim(ylim[0], ylim[1])
            if zlim != False: axes.set_zlim(zlim[0], zlim[1])
        if show: plt.show()
    
    def show(self):
        plt.show()

    def evaluate(self, operation, *args, axes=plt, figure=plt, type='', x=None, y=[], grid=True, title=None, x_label='X', y_label='Y', z_label='Z', show=False, colorbar=False, colorbar_kwargs={}, **kwargs):
        # if not isinstance(y, np.ndarray):
        z = []
        for graph in self.graphs:
            z.append(operation(graph.y_col, *args))
        # # DEBUG
        # print('x', len(x))
        # print('y', len(y))
        # print('z', len(z))
        # print('number of graphs', len(self.graphs))
        if len(y)==0:
            if len(x)!=len(z): print(f'x and z is not the same length.\nx {len(x)} and z {len(z)}')
            else: axes.plot(x, z, **kwargs)
        else:
            # if len(x)!=len(z) and len(y)!=len(z): print(f'x, y, and z is not the same length.\nx {len(x)}, y {len(y)}, z {len(z)}')
            # elif len(x)!=len(z): print(f'x and z is not the same length.\nx {len(x)} and z {len(z)}')
            # elif len(y)!=len(z): print(f'y and z is not the same length.\ny {len(y)} and z {len(z)}')
            if type=='contour':
                CS = axes.tricontour(
                    x,
                    y,
                    z,
                    # np.floor(np.max(z))
                    # antialiased=False,
                    # alpha=0.7,
                    **kwargs
                )
                axes.clabel(CS, fontsize=6)
                if colorbar: figure.colorbar(CS, **colorbar_kwargs) # No worky # Now worky?
            elif type=='contourf':
                CS = axes.tricontourf(
                    x,
                    y,
                    z,
                    # np.floor(np.max(z))
                    # antialiased=False,
                    # alpha=0.7,
                    **kwargs
                )
                if colorbar: figure.colorbar(CS, **colorbar_kwargs) # No worky # Now worky?
                # axes.clabel(CS, fontsize=8)
                # if colorbar: colorbar() # No worky
            # elif type=='streamplot':
                # CS = axes.tricontourf(
                #     x,
                #     y,
                #     z,
                #     # np.floor(np.max(z))
                #     # antialiased=False,
                #     # alpha=0.7,
                #     **kwargs
                # )
                # axes.clabel(CS, fontsize=8)
            else:
                axes.plot_trisurf(
                    x,
                    y,
                    z,
                    antialiased=False,
                    alpha=0.7,
                    **kwargs
                )
                axes.set_zlabel(z_label)
                axes.view_init(azim = 225)
            
        axes.grid(grid, linestyle='--', linewidth=0.5)
        if axes==plt:
            axes.title(title)
            axes.xlabel(x_label)
            axes.ylabel(y_label)
        else:
            axes.set_title(title)
            axes.set_xlabel(x_label)
            axes.set_ylabel(y_label)

        if show: plt.show()


    def print(self, operation, *args, indexes=False, format='', round_to=3):
        if indexes == False: indexes = list(range(len(self.graphs)))

        # print(f'{operation.__name__} of {self.title}')

        # if format == 'latex': print(f'\tSample & {operation.__name__} \\\ \hline')
        for i in indexes:
            if 0 <= i < len(self.graphs):
                if format=='latex': print(f'\t{self.graphs[i].label} & {np.round(operation(self.graphs[i].y_col, *args), round_to)} \\\ ')
                else: print(self.graphs[i].label, '\t', operation(self.graphs[i].y_col, *args))
            else:
                # print(f'{i} is not a valid index. Must be between 0 and {len(self.graphs)-1}')
                print(f'{i} is not a valid index. Must be between {-len(self.graphs)} and {len(self.graphs)-1}')
        # if indexes == False:
        #     for graph in self.graphs:
        #         print(graph.label, '\t', operation(graph.y_col, *args))
        # else:
        #     for i in indexes:
        #         if 0 <= i < len(self.graphs):
        #             print(self.graphs[i].label, '\t', operation(self.graphs[i].y_col, *args))
        #         else:
        #             # print(f'{i} is not a valid index. Must be between 0 and {len(self.graphs)-1}')
        #             print(f'{i} is not a valid index. Must be between {-len(self.graphs)} and {len(self.graphs)-1}')
        # print('')

        # data = [
        #     ["Alice", 30, "New York"],
        #     ["Bob", 24, "London"],
        #     ["Charlie", 35, "Paris"]
        # ]
        # headers = ["Name", "Age", "City"]
        # print(tab.tabulate(data, headers=headers, tablefmt="grid"))

    def print_dataframes(self, indexes = False):
        if indexes == False:
            for i, df in enumerate(self.dataframes):
                print(self.file_paths[i])
                print(list(df))
                print(df)
        else:
            for i in indexes:
                if 0 <= i < len(self.dataframes):
                    print(self.file_paths[i])
                    print(list(self.dataframes))
                    print(self.dataframes)
                else:
                    print(f'{i} is not a valid index. Must be between 0 and {len(self.dataframes)-1}')




    def y_col(self):
        y_cols = []
        for graph in self.graphs:
            # print(y_cols, graph.y_col)
            # new_row = np.array
            y_cols.append(graph.y_col)
        return y_cols
    def x_col(self):
        x_cols = []
        for graph in self.graphs:
            x_cols.append(graph.x_col)
        return x_cols
    def calculate(self, operator, *args):
        y_cols = []
        for graph in self.graphs:
            # print(y_cols, graph.y_col)
            # new_row = np.array
            y_cols.append(graph.y_col)
        result = []
        for y in y_cols:
            result.append(operator(y, *args))
        return result

        # values = []  # Python list for collection

        # for i in range(10):
        #     new_value = np.array([i, i**2])  # example new row
        #     values.append(new_value)

        # # Convert once at the end
        # array = np.array(values)
        # print(array)

