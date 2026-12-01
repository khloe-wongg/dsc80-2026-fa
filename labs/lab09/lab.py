# lab.py


import pandas as pd
import numpy as np
np.set_printoptions(legacy='1.21')
from pathlib import Path
import plotly.express as px

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import FunctionTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer


# ---------------------------------------------------------------------
# QUESTION 1
# ---------------------------------------------------------------------


def simple_pipeline(data):
    log_trans = FunctionTransformer(np.log)
    pl = Pipeline([('log', log_trans), ('lr', LinearRegression())])
    pl.fit(data[['c2']], data['y'])
    prediction = pl.predict(data[['c2']])
    return (pl, prediction)


# ---------------------------------------------------------------------
# QUESTION 2
# ---------------------------------------------------------------------


def multi_type_pipeline(data):
    preproc = ColumnTransformer(transformers=[('c1', 'passthrough', ['c1']),
                                              ('c2', FunctionTransformer(np.log), ['c2']), ('group', OneHotEncoder(), ['group'])])
    pipe = Pipeline([('preprocess', preproc) ,('lr', LinearRegression())])
    pipe.fit(data[['c1', 'c2', 'group']], data['y'])
    predictions = pipe.predict(data[['c1', 'c2', 'group']])
    return (pipe, predictions)


# ---------------------------------------------------------------------
# QUESTION 3
# ---------------------------------------------------------------------


# Imports
from sklearn.base import BaseEstimator, TransformerMixin

class StdScalerByGroup(BaseEstimator, TransformerMixin):

    def __init__(self):
        pass

    def fit(self, X, y=None):
        # X might not be a pandas DataFrame (e.g. a numpy array)
        df = pd.DataFrame(X)

        groups = df.iloc[:, 0]
        values = df.iloc[:, 1:].astype(float)

        # Store the means and SDs for each column (e.g. 'c1' and 'c2'), 
        # for each group (e.g. 'A', 'B', 'C').  
        self.grps_ = values.groupby(groups).agg(['mean', 'std'])

        return self

    def transform(self, X, y=None):
        # X might not be a pandas DataFrame (e.g. a numpy array)
        df = pd.DataFrame(X)

        try:
            getattr(self, "grps_")
        except AttributeError:
            raise RuntimeError("You must fit the transformer before transforming the data!")
        
        groups = df.iloc[:, 0]
        out = df.iloc[:, 1:].astype(float)

        for col in out.columns:
            means = groups.map(self.grps_[(col, 'mean')])
            stds = groups.map(self.grps_[(col, 'std')])
            out[col] = (out[col] - means) / stds

        return out


# ---------------------------------------------------------------------
# QUESTION 4
# ---------------------------------------------------------------------


def eval_toy_model():
    return [(2.7551086974518104, 0.39558507345910765),
 (2.3148336164355268, 0.573324931567333),
 (2.315733947782385, 0.5729929650348397)]


# ---------------------------------------------------------------------
# QUESTION 5
# ---------------------------------------------------------------------



def tree_reg_perf(galton):
    from sklearn.model_selection import train_test_split
    from sklearn.tree import DecisionTreeRegressor
    from sklearn.metrics import mean_squared_error

    x_train, x_test, y_train, y_test = train_test_split(galton.drop(columns = 'childHeight'), galton['childHeight'], test_size=0.25)

    train_error, test_error = [], []
    for depth in range(1, 21):
        pl = DecisionTreeRegressor(max_depth=depth)
        pl.fit(x_train, y_train)
        train_error.append(np.sqrt(mean_squared_error(y_train, pl.predict(x_train))))
        test_error.append(np.sqrt(mean_squared_error(y_test, pl.predict(x_test))))
    return pd.DataFrame({'train_err': train_error, 'test_err': test_error}, index=range(1, 21))

def knn_reg_perf(galton):
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsRegressor
    from sklearn.metrics import mean_squared_error

    x_train, x_test, y_train, y_test = train_test_split(galton.drop(columns = 'childHeight'), galton['childHeight'], test_size=0.25)

    train_error, test_error = [], []
    for reg in range(1, 21):
        pl = KNeighborsRegressor(n_neighbors=reg)
        pl.fit(x_train, y_train)
        train_error.append(np.sqrt(mean_squared_error(y_train, pl.predict(x_train))))
        test_error.append(np.sqrt(mean_squared_error(y_test, pl.predict(x_test))))
    return pd.DataFrame({'train_err': train_error, 'test_err': test_error}, index=range(1, 21))
