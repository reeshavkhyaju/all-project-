

print("Movie Recommender")


import csv
import math


MOVIES_FILE = "movies.csv"
RATINGS_FILE = "ratings.csv"

movie_titles = {}

with open(MOVIES_FILE) as movies_file:
    reader = csv.reader(movies_file)
    next(reader)  # skip the header row
    for movie_id, title, genre, year in reader:
        movie_titles[int(movie_id)] = title

print("Loaded", len(movie_titles), "movies")

# RATINGS_FILE = "ratings.csv"

all_ratings = []

with open(RATINGS_FILE) as ratings_file:
    reader = csv.reader(ratings_file)
    next(reader)
    for user_id, movie_id, rating in reader:
        all_ratings.append((int(user_id), int(movie_id), int(rating)))

print("Loaded", len(all_ratings), "ratings")

user_ids = set()

for user_id, movie_id, rating in all_ratings:
    user_ids.add(user_id)

print("Movies:", len(movie_titles))
print("Ratings:", len(all_ratings))
print("Users:", len(user_ids))

rating_count = {}

for user_id, movie_id, rating in all_ratings:
    rating_count[movie_id] = rating_count.get(movie_id, 0) + 1

most_rated = sorted(
    rating_count.items(),
    key=lambda movie_and_count: movie_and_count[1],
    reverse=True,
)

RECOMMENDATIONS_TO_SHOW = 5

top_movie_ids = [
    movie_id
    for movie_id, count in most_rated[:RECOMMENDATIONS_TO_SHOW]
]

print("Recommendations for Aarav:")
for position, movie_id in enumerate(top_movie_ids, start=1):
    print(f"  {position}. {movie_titles[movie_id]}")

print("Recommendations for Sneha:")
for position, movie_id in enumerate(top_movie_ids, start=1):
    print(f"  {position}. {movie_titles[movie_id]}")

SNEHA = 2

ratings_by_user = {}

for user_id, movie_id, rating in all_ratings:
    if user_id not in ratings_by_user:
        ratings_by_user[user_id] = {}
    ratings_by_user[user_id][movie_id] = rating

print("Sneha's ratings:", ratings_by_user[SNEHA])




LIKED_RATING = 4

def movies_liked_by(ratings_by_user, user_id):
    liked = set()
    for movie_id, rating in ratings_by_user[user_id].items():
        if rating >= LIKED_RATING:
            liked.add(movie_id)
    return liked

def shared_likes(ratings_by_user, user_a, user_b):
    liked_by_a = movies_liked_by(ratings_by_user, user_a)
    liked_by_b = movies_liked_by(ratings_by_user, user_b)
    return len(liked_by_a.intersection(liked_by_b))


print("Sneha & User 5:", shared_likes(ratings_by_user, SNEHA, 5))
print("Sneha & User 9:", shared_likes(ratings_by_user, SNEHA, 9))
print("Sneha & User 12:", shared_likes(ratings_by_user, SNEHA, 12))





def find_closest_user(ratings_by_user, user_id):
    best_user = None
    best_score = 0

    for other_user in ratings_by_user:
        if other_user == user_id:
            continue

        score = shared_likes(ratings_by_user, user_id, other_user)

        if score > best_score:
            best_user = other_user
            best_score = score

    return best_user

closest_user = find_closest_user(ratings_by_user, SNEHA)
print("Sneha's closest match is User", closest_user)
    




LOVED_RATING = 5

def show_recommendations(person_name, movie_ids, movie_titles):
    print(f"Recommendations for {person_name}:")
    for position, movie_id in enumerate(movie_ids, start=1):
        print(f"  {position}. {movie_titles[movie_id]}")

loved_by_twin = []

for movie_id, rating in ratings_by_user[closest_user].items():
    if rating == LOVED_RATING:
        loved_by_twin.append(movie_id)

show_recommendations("Sneha", sorted(loved_by_twin), movie_titles)




def recommend_from(ratings_by_user, source_user, target_user):
    loved_by_source = set()

    for movie_id, rating in ratings_by_user[source_user].items():
        if rating == LOVED_RATING:
            loved_by_source.add(movie_id)

    already_rated = set(ratings_by_user[target_user])

    return sorted(loved_by_source - already_rated)

recommendations = recommend_from(
    ratings_by_user,
    closest_user,
    SNEHA,
)

show_recommendations("Sneha", recommendations, movie_titles)



PRIYA = 3

priya_match = find_closest_user(ratings_by_user, PRIYA)
print("Priya's closest match is User", priya_match)



ROHAN = 4

print("User 12 & Sneha:", shared_likes(ratings_by_user, 12, SNEHA))
print("User 12 & Priya:", shared_likes(ratings_by_user, 12, PRIYA))
print("User 12 & Rohan:", shared_likes(ratings_by_user, 12, ROHAN))



ALL_MOVIE_IDS = sorted(movie_titles)

def ratings_row(ratings_by_user, user_id):
    row = []
    for movie_id in ALL_MOVIE_IDS:
        row.append(ratings_by_user[user_id].get(movie_id, 0))
    return row

print("Sneha:  ", ratings_row(ratings_by_user, SNEHA))
print("User 12:", ratings_row(ratings_by_user, 12))



def agreement_score(row_a, row_b):
    total = 0
    for rating_a, rating_b in zip(row_a, row_b):
        total = total + (rating_a * rating_b)
    return total

sneha_row = ratings_row(ratings_by_user, SNEHA)

print(
    "Sneha & User 5:",
    agreement_score(sneha_row, ratings_row(ratings_by_user, 5)),
)
print(
    "Sneha & User 9:",
    agreement_score(sneha_row, ratings_row(ratings_by_user, 9)),
)



priya_row = ratings_row(ratings_by_user, PRIYA)

print(
    "Priya & User 17:",
    agreement_score(priya_row, ratings_row(ratings_by_user, 17)),
)
print(
    "Priya & User 12:",
    agreement_score(priya_row, ratings_row(ratings_by_user, 12)),
)




def row_size(row):
    total = 0
    for rating in row:
        total = total + (rating * rating)
    return math.sqrt(total)

print("Priya:  ", round(row_size(priya_row), 2))
print("User 17:", round(row_size(ratings_row(ratings_by_user, 17)), 2))
print("User 12:", round(row_size(ratings_row(ratings_by_user, 12)), 2))




def taste_match(ratings_by_user, user_a, user_b):
    row_a = ratings_row(ratings_by_user, user_a)
    row_b = ratings_row(ratings_by_user, user_b)

    agreement = agreement_score(row_a, row_b)
    size_a = row_size(row_a)
    size_b = row_size(row_b)

    if size_a == 0 or size_b == 0:
        return 0.0

    return agreement / (size_a * size_b)

print(
    "Priya & User 17:",
    round(taste_match(ratings_by_user, PRIYA, 17), 3),
)
print(
    "Priya & User 12:",
    round(taste_match(ratings_by_user, PRIYA, 12), 3),
)



def find_best_match(ratings_by_user, user_id):
    best_user = None
    best_score = 0

    for other_user in ratings_by_user:
        if other_user == user_id:
            continue

        score = taste_match(ratings_by_user, user_id, other_user)

        if score > best_score:
            best_user = other_user
            best_score = score

    return best_user

print("Sneha's best match: User", find_best_match(ratings_by_user, SNEHA))
print("Priya's best match: User", find_best_match(ratings_by_user, PRIYA))
print("Rohan's best match: User", find_best_match(ratings_by_user, ROHAN))




priya_match = find_best_match(ratings_by_user, PRIYA)
priya_recs = recommend_from(ratings_by_user, priya_match, PRIYA)

show_recommendations("Priya", priya_recs, movie_titles)



rohan_match = find_best_match(ratings_by_user, ROHAN)
rohan_recs = recommend_from(ratings_by_user, rohan_match, ROHAN)

show_recommendations("Rohan", rohan_recs, movie_titles)




NEIGHBOURS_TO_ASK = 5

def find_top_matches(ratings_by_user, user_id, how_many):
    scores = []

    for other_user in ratings_by_user:
        if other_user == user_id:
            continue

        score = taste_match(ratings_by_user, user_id, other_user)
        scores.append((score, other_user))

    scores.sort(reverse=True)
    return scores[:how_many]

rohan_matches = find_top_matches(
    ratings_by_user,
    ROHAN,
    NEIGHBOURS_TO_ASK,
)

for score, other_user in rohan_matches:
    print("User", other_user, "-", round(score, 3))



def score_movies(ratings_by_user, user_id, top_matches):
    already_rated = ratings_by_user[user_id]
    movie_scores = {}

    for match_score, other_user in top_matches:
        for movie_id, rating in ratings_by_user[other_user].items():
            if movie_id in already_rated:
                continue

            vote = match_score * rating
            movie_scores[movie_id] = movie_scores.get(movie_id, 0) + vote

    return movie_scores


def recommend(ratings_by_user, user_id, how_many):
    top_matches = find_top_matches(
        ratings_by_user,
        user_id,
        NEIGHBOURS_TO_ASK,
    )
    movie_scores = score_movies(ratings_by_user, user_id, top_matches)

    ranked = sorted(
        movie_scores.items(),
        key=lambda movie_and_score: (
            -movie_and_score[1],
            movie_and_score[0],
        ),
    )

    return [
        movie_id
        for movie_id, score in ranked[:how_many]
    ]

rohan_recs = recommend(
    ratings_by_user,
    ROHAN,
    RECOMMENDATIONS_TO_SHOW,
)

show_recommendations("Rohan", rohan_recs, movie_titles)






print("Asking one person:")
for movie_id in recommend_from(ratings_by_user, rohan_match, ROHAN):
    print("  -", movie_titles[movie_id])

print()
print("Asking five people:")
for movie_id in recommend(
    ratings_by_user,
    ROHAN,
    RECOMMENDATIONS_TO_SHOW,
):
    print("  -", movie_titles[movie_id])




# import csv
# import math

# # ---- settings ----
# MOVIES_FILE = "movies.csv"
# RATINGS_FILE = "ratings.csv"
# LIKED_RATING = 4
# LOVED_RATING = 5
# NEIGHBOURS_TO_ASK = 5
# RECOMMENDATIONS_TO_SHOW = 5

# SNEHA = 2
# PRIYA = 3
# ROHAN = 4

# # ---- loading ----
# def load_movie_titles():
#     movie_titles = {}

#     with open(MOVIES_FILE) as movies_file:
#         reader = csv.reader(movies_file)
#         next(reader)
#         for movie_id, title, genre, year in reader:
#             movie_titles[int(movie_id)] = title

#     return movie_titles

# def load_all_ratings():
#     all_ratings = []

#     with open(RATINGS_FILE) as ratings_file:
#         reader = csv.reader(ratings_file)
#         next(reader)
#         for user_id, movie_id, rating in reader:
#             all_ratings.append(
#                 (int(user_id), int(movie_id), int(rating))
#             )

#     return all_ratings

# def build_ratings_by_user(all_ratings):
#     ratings_by_user = {}

#     for user_id, movie_id, rating in all_ratings:
#         if user_id not in ratings_by_user:
#             ratings_by_user[user_id] = {}
#         ratings_by_user[user_id][movie_id] = rating

#     return ratings_by_user

# # ---- calculating ----
# # Move your existing calculation functions here.

# # ---- displaying ----
# # Move show_recommendations() here.

# # ---- program ----
# movie_titles = load_movie_titles()
# all_ratings = load_all_ratings()
# ratings_by_user = build_ratings_by_user(all_ratings)
# ALL_MOVIE_IDS = sorted(movie_titles)

# rohan_recs = recommend(
#     ratings_by_user,
#     ROHAN,
#     RECOMMENDATIONS_TO_SHOW,
# )
# show_recommendations("Rohan", rohan_recs, movie_titles)


ME = 99

my_ratings = {
    1: 5,   # The Matrix
    2: 4,   # Inception
    7: 5,   # Hereditary
    15: 4,  # Coco
    17: 5,  # Parasite
    20: 4,  # Gone Girl
}

ratings_by_user[ME] = my_ratings

print("You rated", len(my_ratings), "movies")







my_match = find_best_match(ratings_by_user, ME)

print("Your closest match is User", my_match)
print(
    "Taste match:",
    round(taste_match(ratings_by_user, ME, my_match), 3),
)
print()

my_recs = recommend(
    ratings_by_user,
    ME,
    RECOMMENDATIONS_TO_SHOW,
)

show_recommendations("You", my_recs, movie_titles)






