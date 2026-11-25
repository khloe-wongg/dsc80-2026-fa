# lab.py


import pandas as pd
import numpy as np
np.set_printoptions(legacy='1.21')
import itertools
import plotly.express as px
import statsmodels.api as sm
from pathlib import Path
from sklearn.preprocessing import Binarizer, QuantileTransformer, FunctionTransformer

import warnings
warnings.filterwarnings('ignore')


# ---------------------------------------------------------------------
# QUESTION 1
# ---------------------------------------------------------------------


def best_transformation():
    return 1


# ---------------------------------------------------------------------
# QUESTION 2
# ---------------------------------------------------------------------



def create_ordinal(df):
    orders = {
        'cut' : ['Fair', 'Good', 'Very Good', 'Premium', 'Ideal'],
        'color' : ['J', 'I', 'H', 'G', 'F', 'E', 'D'],
        'clarity' : ['I1', 'SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF']
    }
    out = {f'ordinal_{col}' : df[col].map({v: i for i, v in enumerate(order)}) for col, order in orders.items()}
    return pd.DataFrame(out)


# ---------------------------------------------------------------------
# QUESTION 3
# ---------------------------------------------------------------------



def create_one_hot(df):
    cate = ['cut', 'color', 'clarity']
    out = {}
    for col in cate:
        for val in df[col].unique():
            out[f'one_hot_{col}_{val}'] = (df[col] == val).astype(int)
    return pd.DataFrame(out)


def create_proportions(df):
    cate = ['cut', 'color', 'clarity']
    out = {f'proportion_{col}': df[col].map(df[col].value_counts(normalize=True)) for col in cate}
    return pd.DataFrame(out)

# ---------------------------------------------------------------------
# QUESTION 4
# ---------------------------------------------------------------------


def create_quadratics(df):
    quant = ['carat', 'depth', 'table', 'x', 'y', 'z']
    out = {}
    for c1, c2 in itertools.combinations(quant, 2):
        out[f'{c1} * {c2}'] = df[c1] * df[c2]
    return pd.DataFrame(out)


# ---------------------------------------------------------------------
# QUESTION 5
# ---------------------------------------------------------------------



def comparing_performance():
    return [0.8493305264354858, 1548.5331930613177, 'x', 'carat * x', 'ordinal_color', 1434.8400089047343]


# ---------------------------------------------------------------------
# QUESTION 6
# ---------------------------------------------------------------------


class TransformDiamonds(object):
    
    def __init__(self, diamonds):
        self.data = diamonds
        
    # Question 6.1
    def transform_carat(self, data):
        binarizer = Binarizer(threshold = 1)
        return binarizer.fit_transform(data[['carat']])
    
    # Question 6.2
    def transform_to_quantile(self, data):
        qt = QuantileTransformer(n_quantiles=100)
        qt.fit(self.data[['carat']])
        return qt.transform(data[['carat']])
    
    # Question 6.3
    def transform_to_depth_pct(self, data):
        def depth_pct(arr):
            arr = np.asarray(arr)
            return 100 * (2 * arr[:, 2]) / (arr[:, 0] + arr[:, 1])
        ft = FunctionTransformer(depth_pct)
        return ft.transform(data[['x', 'y', 'z']])
