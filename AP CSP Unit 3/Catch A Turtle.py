import turtle as t
import random as r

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
    else:
        timersprite.write("Timer: " + str(timer), font=font)
        timer -= 1
        timersprite.getscreen().ontimer(countdown, counter_interval)

# call functions and loop screen
sprite.onclick(moveturtle)
countdown()
wn.mainloop()
