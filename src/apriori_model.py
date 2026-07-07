"""
==========================================================
Apriori Model Module
==========================================================

This module performs:
1. One-Hot Encoding
2. Frequent Itemset Mining
3. Association Rule Generation
"""

import pandas as pd

from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori
from mlxtend.frequent_patterns import association_rules


def encode_transactions(transaction_list):
    """
    One-hot encode transaction data.

    Parameters
    ----------
    transaction_list : list

    Returns
    -------
    pandas.DataFrame
        One-hot encoded transaction matrix.
    """

    encoder = TransactionEncoder()

    encoded_array = encoder.fit(transaction_list).transform(transaction_list)

    basket = pd.DataFrame(
        encoded_array,
        columns=encoder.columns_
    )

    return basket


def generate_frequent_itemsets(
    basket,
    min_support=0.01
):
    """
    Generate frequent itemsets using Apriori.

    Parameters
    ----------
    basket : pandas.DataFrame

    min_support : float

    Returns
    -------
    pandas.DataFrame
    """

    frequent_itemsets = apriori(
        basket,
        min_support=min_support,
        use_colnames=True
    )

    return frequent_itemsets


def generate_association_rules(
    frequent_itemsets,
    min_confidence=0.30,
    min_lift=1.0
):
    """
    Generate association rules.

    Parameters
    ----------
    frequent_itemsets : pandas.DataFrame

    min_confidence : float

    min_lift : float

    Returns
    -------
    pandas.DataFrame
    """

    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=min_confidence
    )

    rules = rules[
        rules["lift"] >= min_lift
    ]

    submission = rules[
        [
            "antecedents",
            "consequents",
            "support",
            "confidence",
            "lift"
        ]
    ].copy()

    return frequent_itemsets, submission