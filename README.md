# 🥐 Bakery Purchase Pattern Analysis Using Apriori Algorithm

A Data Mining project that applies the **Apriori Algorithm** to discover **frequent itemsets and association rules** from bakery transaction data. The model identifies products that are frequently purchased together, helping businesses improve **product recommendations, bundling strategies, and marketing decisions**.

---

## 📖 Project Overview

Understanding customer purchasing behavior is important for improving sales strategies in retail businesses.

This project uses the **Apriori Algorithm**, a popular association rule mining technique, to analyze bakery transactions and discover relationships between products.

The model identifies:

- Frequently purchased product combinations.
- Strong association rules between items.
- Customer buying patterns using support, confidence, and lift metrics.

---

## 🎯 Objectives

- Load and preprocess bakery transaction data.
- Convert transaction records into machine learning compatible format.
- Apply one-hot encoding for transaction analysis.
- Discover frequent itemsets using the Apriori algorithm.
- Generate association rules using confidence and lift metrics.
- Identify products commonly purchased together.
- Export analysis results for further business insights.

---

## 📂 Project Structure

```text
Bakery-Purchase-Pattern-Analysis-Apriori/
│
├── data/
│   └── bread_basket.csv
│
├── notebooks/
│   └── Bakery_Purchase_Pattern_Analysis.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py
│   ├── apriori_model.py
│   └── utils.py
│
├── outputs/
│   ├── frequent_itemsets.csv
│   └── association_rules.csv
│
├── requirements.txt
├── .gitignore
├── LICENSE
├── README.md
└── main.py
```

---

## 📊 Dataset Information

The dataset contains bakery purchase transactions with customer purchase details.

| Feature | Description |
|----------|-------------|
| Transaction | Unique transaction identifier |
| Item | Bakery product purchased |

The transaction data is converted into a one-hot encoded format where:

- Rows represent transactions.
- Columns represent bakery products.
- Values represent whether an item was purchased or not.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- MLxtend
- Jupyter Notebook

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/Ebbeju-Lankapalli/Bakery-Purchase-Pattern-Analysis-Apriori.git
```

Move into the project directory:

```bash
cd Bakery-Purchase-Pattern-Analysis-Apriori
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

Execute the complete analysis pipeline:

```bash
python main.py
```

The pipeline performs:

1. Data loading and preprocessing.
2. Transaction encoding.
3. Frequent itemset generation.
4. Association rule mining.
5. Saving generated results.

---

## 📈 Apriori Algorithm Parameters

| Parameter | Description |
|-----------|-------------|
| Minimum Support | Minimum frequency required for itemsets |
| Minimum Confidence | Reliability of generated rules |
| Minimum Lift | Strength of association between items |

Example configuration:

| Parameter | Value |
|-----------|------:|
| Algorithm | Apriori |
| Minimum Support | 0.01 |
| Minimum Confidence | 0.30 |
| Minimum Lift | 1.0 |

---

## 🔗 Association Rule Metrics

### Support

Measures how frequently an itemset appears in transactions.

```
Support = Transactions containing itemset / Total transactions
```

### Confidence

Measures the probability of purchasing one item when another item is purchased.

```
Confidence(A → B) = Support(A ∪ B) / Support(A)
```

### Lift

Measures how strongly two products are associated compared to random occurrence.

```
Lift = Confidence(A → B) / Support(B)
```

---

## 📁 Generated Outputs

Running the project generates:

- `outputs/frequent_itemsets.csv`
- `outputs/association_rules.csv`

### Frequent Itemsets Output

Contains:

- Item combinations
- Support values

### Association Rules Output

Contains:

- Antecedents
- Consequents
- Support
- Confidence
- Lift

---

## 📊 Business Applications

This project can be used for:

- 🛒 Product recommendation systems.
- 📦 Bundle offer creation.
- 🏪 Store layout optimization.
- 🎯 Targeted marketing campaigns.
- 📈 Customer purchase behavior analysis.

---

## 🚀 Future Improvements

- Build an interactive dashboard using Streamlit.
- Develop a recommendation system using discovered rules.
- Apply advanced association algorithms like FP-Growth.
- Add product-level sales forecasting.
- Deploy as a web application.

---

## 👨‍💻 Author

**Ebbeju Lankapalli**

- GitHub: https://github.com/Ebbeju-Lankapalli

---