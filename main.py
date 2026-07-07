"""
==========================================================
Main Entry Point
==========================================================

This script runs the complete Bakery Purchase Pattern
Analysis workflow using the Apriori algorithm.

Workflow:
1. Load dataset
2. Preprocess data
3. Create transactions
4. Encode transactions (one-hot encoding)
5. Generate frequent itemsets
6. Generate association rules
7. Save results to CSV
"""

import os
from pathlib import Path

from src import (
    create_output_directory,
    create_transactions,
    encode_transactions,
    generate_association_rules,
    generate_frequent_itemsets,
    load_dataset,
    preprocess_data,
    print_project_banner,
    save_dataframe,
)


def main():
    """Execute the Apriori analysis workflow."""

    # Print project banner
    print_project_banner()
    print()

    # Define paths
    project_root = Path(__file__).resolve().parent
    data_path = project_root / "data" / "bread_basket.csv"
    output_dir = project_root / "outputs"

    # Step 1: Create output directory
    print("Step 1: Creating output directory...")
    create_output_directory(str(output_dir))
    print(f"Output directory ready: {output_dir}\n")

    # Step 2: Load dataset
    print("Step 2: Loading dataset...")
    if not data_path.exists():
        raise FileNotFoundError(f"Dataset not found: {data_path}")
    df = load_dataset(str(data_path))
    print(f"Dataset loaded. Shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}\n")

    # Step 3: Preprocess data
    print("Step 3: Preprocessing data...")
    df_clean = preprocess_data(df)
    print(f"Data cleaned. Shape: {df_clean.shape}")
    print(f"Unique items: {df_clean['Item'].nunique()}\n")

    # Step 4: Create transactions
    print("Step 4: Creating transactions...")
    transactions = create_transactions(df_clean)
    print(f"Number of transactions: {len(transactions)}")
    print(f"Sample transaction: {transactions[0]}\n")

    # Step 5: Encode transactions
    print("Step 5: Encoding transactions (one-hot encoding)...")
    basket = encode_transactions(transactions)
    print(f"Encoded basket shape: {basket.shape}")
    print(f"Items (columns): {basket.columns.tolist()}\n")

    # Step 6: Generate frequent itemsets
    print("Step 6: Generating frequent itemsets...")
    min_support = 0.01
    frequent_itemsets = generate_frequent_itemsets(
        basket,
        min_support=min_support
    )
    print(f"Frequent itemsets found: {len(frequent_itemsets)}")
    print(f"(min_support={min_support})\n")

    # Step 7: Generate association rules
    print("Step 7: Generating association rules...")
    min_confidence = 0.30
    min_lift = 1.0
    rules = generate_association_rules(
        frequent_itemsets,
        min_confidence=min_confidence,
        min_lift=min_lift
    )
    print(f"Association rules generated: {len(rules)}")
    print(f"(min_confidence={min_confidence}, min_lift={min_lift})\n")

    # Step 8: Save results
    print("Step 8: Saving results...")
    frequent_itemsets_path = output_dir / "frequent_itemsets.csv"
    rules_path = output_dir / "association_rules.csv"

    save_dataframe(frequent_itemsets, str(frequent_itemsets_path))
    save_dataframe(rules, str(rules_path))

    print()
    print("=" * 60)
    print("Analysis Complete!")
    print("=" * 60)
    print(f"Results saved to: {output_dir}")
    print()


if __name__ == "__main__":
    main()
