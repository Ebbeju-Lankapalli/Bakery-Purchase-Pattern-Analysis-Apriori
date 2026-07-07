"""
==========================================================
Utility Functions
==========================================================

This module contains helper functions used throughout
the Bakery Purchase Pattern Analysis project.
"""

import os


def create_output_directory(directory):
    """
    Create the output directory if it does not exist.

    Parameters
    ----------
    directory : str
        Output directory path.
    """

    os.makedirs(directory, exist_ok=True)


def save_dataframe(df, file_path):
    """
    Save a DataFrame as a CSV file.

    Parameters
    ----------
    df : pandas.DataFrame
        DataFrame to save.

    file_path : str
        Output CSV file path.
    """

    df.to_csv(file_path, index=False)

    print(f"Saved: {file_path}")


def print_project_banner():
    """
    Print the project title.
    """

    print("=" * 60)
    print("Bakery Purchase Pattern Analysis using Apriori Algorithm")
    print("=" * 60)