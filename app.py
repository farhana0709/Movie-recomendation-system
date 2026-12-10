
from embedding import create_embedding
from similarity import cosine_similarity
import os

# Genre files
genre_files = {
    "action": "action.txt",
    "comedy": "comedy.txt",
    "horror": "horror.txt",
    "drama": "drama.txt",
    "sci-Fi": "sci-Fi.txt",
    "animation": "animation.txt",
    "thriller": "thriller.txt",
    "fantasy": "fantasy.txt",
}

# Load all movies
movies = {}

for genre, filename in genre_files.items():

    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        continue

    with open(filename, "r", encoding="utf-8") as file:

        for line in file:

            if ":" in line:

                name, description = line.strip().split(":", 1)

                movies[name.strip()] = {
                    "description": description.strip(),
                    "genre": genre
                }

# Create movie embeddings
movie_embeddings = {}

print("\nLoading movie embeddings...")

for name, details in movies.items():

    movie_embeddings[name] = create_embedding(
        details["description"]
    )

print("\n" + "=" * 45)
print("     AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 45)

while True:

    user_input = input(
        "\nWhat type of movie do you like? "
    )

    if user_input.lower() == "quit":
        print("Thank you!")
        break

    # Create user embedding
    user_embedding = create_embedding(user_input)

    scores = {}

    # Calculate similarity
    for name, embedding in movie_embeddings.items():

        score = cosine_similarity(
            user_embedding,
            embedding
        )

        scores[name] = score

    # Get top 3 recommendations
    recommendations = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:3]

    print("\nRecommended Movies:")
    print("-" * 45)

    for name, score in recommendations:

        print("Movie:", name)
        print("Genre:", movies[name]["genre"])
        print("Description:", movies[name]["description"])
        print("Similarity Score:", round(float(score), 3))
        print("-" * 45)
