# %% [markdown]
# # Advanced Data Visualization with Seaborn
# This notebook demonstrates Seaborn’s full suite of advanced plotting functions, covering:
# 1. Categorical Plots: boxplot, violinplot, boxenplot, swarmplot, catplot
# 2. Matrix Plots: heatmap, clustermap, correlation matrices
# 3. Distribution & Relationship Plots: histplot, kdeplot, displot, jointplot, pairplot, regplot, lmplot
#
# We’ll use the built-in `tips` and `iris` datasets for examples.

# %% [markdown]
# ## 1. Setup & Load Data

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a clean aesthetic style
sns.set_theme(style="whitegrid", palette="pastel")

# Load example datasets
tips = sns.load_dataset("tips")
iris = sns.load_dataset("iris")

# Quick peek
print("Tips dataset head:")
display(tips.head())
print("\nIris dataset head:")
display(iris.head())

# %% [markdown]
# ## 2. Categorical Plots
# ### 2.1 Boxplot
# Visualize distribution and detect outliers by category.

# %%
plt.figure(figsize=(6,4))
sns.boxplot(
    x="day",               # categorical axis
    y="total_bill",        # numerical variable
    hue="smoker",          # split by another category
    data=tips,
    palette="Set2",
    showfliers=False        # show outliers
)
plt.title("Boxplot of Total Bill by Day & Smoker Status")
plt.legend(title="Smoker")
plt.tight_layout()
plt.show()
