import pandas as pd
from textblob import TextBlob

try:
     df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print("Error: File not found.")
    exit()

genres = sorted({g.strip() for row in df["Genre"].dropna() for g in row.split(",")})

def recommend(genre=None, mood=None, rating=None, n=5):
    data = df

    if genre:
        data = data[data["Genre"].str.contains(genre, case=False, na=False)]
    if rating:
        data = data[data["IMDB_Rating"] >= rating]

    results = []
    
    for _, row in data.iterrows():
        overview = row.get("Overview")
        if pd.isna(overview):
            continue
        
        polarity = TextBlob(overview).sentiment.polarity
        
        if mood and polarity < 0:
            continue

        results.append((row["Series_Title"], polarity))

        if len(results) == n:
            break
        
        return results
    
print("🎬Movie recommendation\n")
    
name = input("Enter your name: ")
print(f"Hello {name}!\n")

print("Available genres:")
for g in genres:
    print("-", g)

genre = input("\nEnter genre: ")
mood = input("How do you feel today? ")
rating_input = input("Enter minimum rating (or press Enter to skip): ")

rating = float(rating_input) if rating_input else None

recs = recommend(genre, mood, rating)

print("\nRecommended Movies:")
if recs:
    for i, (title, pol) in enumerate(recs, 1):
        print(f"{i}. {title} (Sentiment: {pol:.2f})")
else:
    print("No movies found.")