"""
Bakery Purchase Pattern Analysis - src package

Core modules for data preprocessing, Apriori analysis, and utilities.
"""

from src.data_preprocessing import (
    create_transactions,
    load_dataset,
    preprocess_data,
)
from src.apriori_model import (
    encode_transactions,
    generate_association_rules,
    generate_frequent_itemsets,
)
from src.utils import (
    create_output_directory,
    print_project_banner,
    save_dataframe,
)

__all__ = [
    # Data preprocessing
    "load_dataset",
    "preprocess_data",
    "create_transactions",
    # Apriori modeling
    "encode_transactions",
    "generate_frequent_itemsets",
    "generate_association_rules",
    # Utilities
    "create_output_directory",
    "save_dataframe",
    "print_project_banner",
]
