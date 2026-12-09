
# leaderboard.py
# The leaderboard module to be used in Activity 1.2.2

# Set the levels of scoring
bronze_score = 15
silver_score = 20
gold_score = 25


# Return names in the leaderboard file
def get_names(file_name):
    names = []

    with open(file_name, "r") as leaderboard_file:
        for line in leaderboard_file:
            leader_name = line.strip().split(",")[0]
            names.append(leader_name)

    return names


# Return scores from the leaderboard file
def get_scores(file_name):
    scores = []

    with open(file_name, "r") as leaderboard_file:
        for line in leaderboard_file:
            leader_score = line.strip().split(",")[1]
            scores.append(int(leader_score))

    return scores


# Update leaderboard by inserting the current player and score
def update_leaderboard(file_name, leader_names, leader_scores,
                       player_name, player_score):

    # Find the correct position for the player's score
    index = 0

    while index < len(leader_scores):
        if player_score >= leader_scores[index]:
            break
        index += 1

    # Insert the player's name and score
    leader_names.insert(index, player_name)
    leader_scores.insert(index, player_score)

    # Keep only the top 5 players
    leader_names[:] = leader_names[:5]
    leader_scores[:] = leader_scores[:5]

    # Store the updated leaderboard in the file
    with open(file_name, "w") as leaderboard_file:
        for i in range(len(leader_names)):
            leaderboard_file.write(
                leader_names[i] + "," + str(leader_scores[i]) + "\n"
            )


# Draw leaderboard and display a message to player

def draw_leaderboard(high_scorer, leader_names, leader_scores,
                     turtle_object, player_score):

    font_setup = ("Arial", 16, "normal")

    turtle_object.clear()
    turtle_object.penup()
    turtle_object.hideturtle()

    # Starting position
    turtle_object.goto(-160, 150)


    # Move down
    turtle_object.goto(-160, 110)

    # Display leaderboard
    for i in range(len(leader_names)):
        turtle_object.write(
            str(i + 1) + "\t" + leader_names[i] + "\t" +
            str(leader_scores[i]),
            font=font_setup
        )

        turtle_object.goto(-160, turtle_object.ycor() - 30)

    # Display leaderboard message
    turtle_object.goto(-160, turtle_object.ycor() - 20)

    if high_scorer:
        turtle_object.write(
            "Congratulations! You made the leaderboard!",
            font=("Arial", 14, "normal")
        )
    else:
        turtle_object.write(
            "Sorry! You didn't make the leaderboard.",
            font=("Arial", 14, "normal")
        )

    # Display medal message
    turtle_object.goto(-160, turtle_object.ycor() - 35)

    if player_score >= gold_score:
        turtle_object.write("You earned a gold medal!",
                            font=font_setup)

    elif player_score >= silver_score:
        turtle_object.write("You earned a silver medal!",
                            font=font_setup)

    elif player_score >= bronze_score:
        turtle_object.write("You earned a bronze medal!",
                            font=font_setup)
