import pandas as pd

movies = pd.read_csv(r"C:\Users\Lenovo\Downloads\ml-latest-small\ml-latest-small\movies.csv")
ratings = pd.read_csv(r"C:\Users\Lenovo\Downloads\ml-latest-small\ml-latest-small\ratings.csv")

print("Movies Data:")
print(movies.head())

print("\nRatings Data:")
print(ratings.head())

step 2 :
data = pd.merge(ratings, movies, on="movieId")
print(data.head())

step 3:
movie_ratings = data.groupby("title")["rating"].mean().sort_values(ascending=False)
print(movie_ratings.head(10))

