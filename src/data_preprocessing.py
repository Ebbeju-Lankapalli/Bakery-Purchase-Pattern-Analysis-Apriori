"""
==========================================================
Data Preprocessing Module
==========================================================

This module loads and preprocesses the bakery transaction
dataset before applying the Apriori algorithm.
"""

import pandas as pd


def load_dataset(file_path):
    """
    Load the bakery dataset.

    Parameters
    ----------
    file_path : str
        Path to the dataset.

    Returns
    -------
    pandas.DataFrame
        Loaded dataset.
    """

    return pd.read_csv(file_path)


def preprocess_data(df):
    """
    Clean the bakery dataset.

    Steps
    -----
    1. Keep only Transaction and Item columns.
    2. Remove duplicate items within the same transaction.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    pandas.DataFrame
        Cleaned dataset.
    """

    df = df[["Transaction", "Item"]]

    df = df.drop_duplicates()

    return df


def create_transactions(df):
    """
    Group items by transaction.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    list
        List of transactions.
    """

    transaction_list = (
        df.groupby("Transaction")["Item"]
        .apply(list)
        .tolist()
    )

    return transaction_list