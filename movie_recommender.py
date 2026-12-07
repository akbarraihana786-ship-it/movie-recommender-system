import pandas as pd

# Movie Dataset
data = {
    'Title': ['Leo', 'Jailer', 'Vikram', 'Master', 'Jawan', 'Pathaan', 'KGF', 'Pushpa', 'Love Today', '96', 'Premam', '3 Idiots', 'Dangal', 'Kantara', 'Arjun Reddy', 'Vikram Vedha', 'Kaithi', 'Don', 'Doctor', 'Beast'],
    'Genre': ['Action', 'Action', 'Action', 'Action', 'Action', 'Action', 'Action', 'Action', 'Love', 'Love', 'Love', 'Comedy', 'Drama', 'Action', 'Love', 'Action', 'Action', 'Comedy', 'Comedy', 'Action'],
    'Rating': [7.2, 7.1, 8.4, 7.3, 7.0, 6.9, 8.2, 7.6, 8.0, 8.5, 8.1, 8.4, 8.3, 8.2, 7.9, 8.2, 8.4, 7.0, 7.4, 6.5]
}

df = pd.DataFrame(data)
print(df)

movie = input("Enter a movie name: ")

# Find genre of selected movie
genre = df[df['Title'] == movie]['Genre'].values[0]

print(f"\nBecause you watched {movie}, you may also like:")
result = df[(df['Genre'] == genre) & (df['Title'] != movie)].sort_values(by='Rating', ascending=False).head(5)
print(result)
