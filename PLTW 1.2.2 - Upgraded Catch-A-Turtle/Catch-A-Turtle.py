import turtle as t
import random as r
import Leaderboard as lb

# Set up Window
wn = t.Screen()
wn.title("Catch-A-Turtle!")

# Variables
timer = 20
score = 0
counter_interval = 1000
font = ("Arial")
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'lightpink', 'hotpink', 'deeppink', 'darkorange', 'coral', 'tomato', 'salmon', 'maroon', 'brown', 'royalblue', 'cornflowerblue']
my_turtles = ['square', 'circle', 'turtle', 'classic', 'arrow', 'triangle']


# Turtle Objects
sprite = t.Turtle()
sprite.shape("turtle")
sprite.color("orange")
sprite.penup()

scoresprite = t.Turtle()
scoresprite.penup()
scoresprite.goto(350, -275)
scoresprite.write("Score: " + str(score), font)
scoresprite.hideturtle()

timersprite = t.Turtle()
timersprite.penup()
timersprite.goto(350, -300)
timersprite.write("Time Remaining: " + str(timer), align="right", font=font)
timersprite.hideturtle()

namebox = wn.textinput("What is your name?","What is your name? ")
lbfilename = "a122_leaderboard.txt"
wn.title("Catch-A-Turtle! Session: " + str(namebox))


def manage_leaderboard():
  global score
  global spot
  leader_names_list = lb.get_names(lbfilename)
  leader_scores_list = lb.get_scores(lbfilename)
  if (len(leader_scores_list) < 5 or score >= leader_scores_list[4]):
    lb.update_leaderboard(lbfilename, leader_names_list, leader_scores_list, namebox, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list, sprite, score)
  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, sprite, score)

def moveturtle(x,y):
    x = r.randint(-300,300)
    y = r.randint(-300,300)
    sprite.stamp()
    sprite.goto(x,y)
    
    sprite.color(r.choice(colors))
    sprite.shape(r.choice(my_turtles))
    updatescore()

def updatescore():
    global score, score_turtle
    score += 1
    scoresprite.clear()
    scoresprite.write("Score: " + str(score), align="left", font=font)

def countdown():
    global timer, timer_up
    timersprite.clear()
    if timer <= 0:
        timersprite.write("Time's Up", font=font)
        timer_up = True
        sprite.hideturtle()
        manage_leaderboard()
    else:
        timersprite.write("Timer: " + str(timer), font=font)
        timer -= 1
        timersprite.getscreen().ontimer(countdown, counter_interval)
    

# call functions and loop screen
sprite.onclick(moveturtle)
countdown()
wn.mainloop()
