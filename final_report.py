watchlist = [
    {"title": "Stranger Things", "genre": "Sci-Fi", "watched": False},
    {"title": "The Office", "genre": "Comedy", "watched": True},
    {"title": "Breaking Bad", "genre": "Drama", "watched": True},
    {"title": "The Last of Us", "genre": "Action", "watched": False}
]


def show_all():
    print("Full watchlist")
    for item in watchlist:
        # Use the title and genre keys to get their values.
        print(f"{item['title']} - {item['genre']}")


def show_pending():
    print("\nStill to watch")
    for item in watchlist:
        # Use the watched key to check the show's status.
        if item["watched"] == False:
            # Get the title and genre from this show's dictionary.
            print(f"{item['title']} - {item['genre']}")


show_all()
show_pending()
