import turtle
import pandas
data = pandas.read_csv("50_states.csv")
states = data["state"].to_list()

screen = turtle.Screen()
screen.title("US STATES GAME")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
guess_states = []
while len(guess_states)<50:
    answer_state = screen.textinput(title=f"{len(guess_states)}/50 scores correct",prompt="what is another state").title()
    if answer_state == "Exit":
        not_guessed_state = [state for state in states if state not in guess_states]
        new_data = pandas.DataFrame(not_guessed_state)
        new_data.to_csv("not guessed states.csv")
        break
    if answer_state in states:
        guess_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(x=state_data.x.item(),y=state_data.y.item())
        t.write(answer_state)



