import pandas as pd

# Step 1: Create the dataset
data = pd.DataFrame({
    "Movie": ["Inception", "Avengers", "Titanic", "Joker", "Parasite", "The Dark Knight"],
    "Genre": ["Sci-Fi", "Action", "Romance", "Drama", "Thriller", "Action"],
    "Year": [2010, 2012, 1997, 2019, 2019, 2008],
    "Rating": [8.8, 8.1, 7.8, 8.5, 8.6, 9.0],
    "Votes": [2000000, 1500000, 1100000, 1000000, 700000, 2300000]
})

# Step 2: Add Popularity column (case-sensitive column names!)
data['Popularity'] = data['Rating'] * data['Votes'] / 100000
print("Updated Table with Popularity:")
print(data)

# Step 3: Filter Action movies
action_movies = data[data['Genre'] == "Action"]
print("\nAction Movies:")
print(action_movies)

# Step 4: Average rating per genre
avg_rating = data.groupby('Genre')['Rating'].mean()
print("\nAverage Rating per Genre:")
print(avg_rating)
