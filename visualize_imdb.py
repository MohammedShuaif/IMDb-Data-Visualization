

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load IMDb dataset
df = pd.read_csv("IMDb_Cleaned.csv")

# Display first 5 rows
print("IMDb DATASET:")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION:")
df.info()


# Chart 1: IMDb Rating Distribution

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="IMDb_Rating",
    bins=10,
    kde=True
)

plt.title("Distribution of IMDb Movie Ratings")
plt.xlabel("IMDb Rating")
plt.ylabel("Number of Movies")

plt.tight_layout()
plt.savefig("charts/IMDb_Rating_Distribution.png", dpi=300)
plt.show()


# Chart 2: Top 10 Highest-Rated Movies

top_10_movies = df.sort_values(
    by="IMDb_Rating",
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_movies,
    x="IMDb_Rating",
    y="Movie_Title",
    color="skyblue"
)

plt.title("Top 10 Highest-Rated IMDb Movies")
plt.xlabel("IMDb Rating")
plt.ylabel("Movie Title")

plt.tight_layout()
plt.savefig("charts/Top_10_Highest_Rated_Movies.png", dpi=300)
plt.show()


# Chart 3: Top 10 Most-Voted Movies

# Clean and convert vote counts

def convert_votes(value):

    value = str(value).strip()

    value = value.replace("\xa0", "")
    value = value.replace("(", "")
    value = value.replace(")", "")
    value = value.replace(",", "")

    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000

    elif value.endswith("K"):
        return float(value[:-1]) * 1_000

    else:
        return float(value)


df["Vote_Count"] = df["Vote_Count"].apply(convert_votes)


# Select Top 10 Most-Voted Movies

top_10_voted = df.sort_values(
    by="Vote_Count",
    ascending=False
).head(10)


# Create Bar Chart

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_voted,
    x="Vote_Count",
    y="Movie_Title",
    color="orange"
)

plt.title("Top 10 Most-Voted IMDb Movies")
plt.xlabel("Number of Votes")
plt.ylabel("Movie Title")

plt.tight_layout()
plt.savefig("charts/Top_10_Most_Voted_Movies.png", dpi=300)
plt.show()


print("\nAll three visualizations generated successfully!")
