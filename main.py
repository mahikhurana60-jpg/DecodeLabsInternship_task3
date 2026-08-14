from data import movies
from recommendation import get_recommendations


print("=" * 50)
print("       AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 50)

print("\nAvailable interests:")
print("action, adventure, superhero, sci-fi")
print("space, drama, romance, thriller")
print("animation, comedy, family, horror")
print("mystery, fantasy")

user_input = input(
    "\nEnter your interests separated by commas: "
)

user_preferences = [
    item.strip().lower()
    for item in user_input.split(",")
]

recommendations = get_recommendations(
    user_preferences,
    movies
)

print("\n" + "=" * 50)
print("             RECOMMENDATIONS")
print("=" * 50)

if recommendations:

    for i, movie in enumerate(recommendations[:5], 1):

        print(
            f"{i}. {movie['title']} "
            f"→ {movie['score']:.2f}% Match"
        )

else:
    print("Sorry! No matching movies found.")

print("=" * 50)