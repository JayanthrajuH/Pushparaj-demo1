from flask import Flask, request

app = Flask(__name__)

html_top = """
<!DOCTYPE html>
<html>
<head>
    <title>Pushparaj Adventure</title>
    <style>
        
        
        button {
            background: #444; color: white; padding: 10px 25px;
            border: none; margin: 10px; border-radius: 5px; cursor: pointer;
        }
        button:hover { background: #666; }
        pre { white-space: pre-wrap; }
    </style>
</head>
<body>
<div class="box">
"""

html_bottom = """
</div>
</body>
</html>
"""

def page(text, stage=None, buttons=None, **hidden):
    html = html_top
    html += f"<pre>{text}</pre>"

    if stage != "end":
        html += "<form method='POST'>"
        html += f"<input type='hidden' name='stage' value='{stage}'>"

        for key, value in hidden.items():
            html += f"<input type='hidden' name='{key}' value='{value}'>"

        if buttons:
            for b in buttons:
                html += f"<button name='{stage}' value='{b}'>{b}</button>"
        html += "</form>"
    else:
        # Add "Play Again" button automatically on endings
        html += "<form action='/' method='get'><button type='submit'>Play Again</button></form>"

    html += html_bottom
    return html


@app.route("/", methods=["GET", "POST"])
def game():
    stage = request.form.get("stage", "start")
    choice1 = request.form.get("choice1", "")
    choice2 = request.form.get("choice2", "")
    choice3 = request.form.get("choice3", "")
    choice4 = request.form.get("choice4", "")

    if stage == "start":
        text = """Welcome to the cave that posses mystery and challenges.
Will the great Pushparaj be able to find the scroll many souls once sought?

On a long and creepy night,
Pushparaj enters the cave with sheer will and a torchlight.
The adventure ahead is not going to be easy.

BEWARE OF ALL THE CHOICES YOU MAKE
Good luck

You've come to the entrance of the cave.
There is a narrow path where you have to crawl
OR
You could climb the big boulder."""
        return page(text, "choice1", ["Crawl", "Climb"])

    if stage == "choice1":
        if choice1.lower() == "crawl":
            text = """You crawl through the tight spaces.
You're anxious about getting crushed any moment.
You come across two different routes:
One is bigger and seems safer.
OR
The other is even smaller than the path you're in."""
            return page(text, "choice2", ["Big", "Small"], choice1=choice1)

        else:
            return page("A hungry poisonous snake has been waiting.\nSadly, you become its meal.\n\nGAME OVER.", "end")

    if stage == "choice2":
        if choice2.lower() == "big":
            text = """You reach an open area. You thank your instincts.
You feel something is off.
You feel like being watched.

SUDDENLY A EAGLE FLIES TOWARDS YOU
The eagle sits on your shoulder instead of hurting you.
It seems to accompany you for the rest of the journey.

You and the eagle come at an impass."""
            return page(text, "choice3",
                        ["Right", "Left", "Straight"],
                        choice1=choice1, choice2=choice2)

        else:
            return page("The narrow tunnel squeezes tighter…\nYou get stuck.\nYou cannot move.\n\nGAME OVER.", "end")

    if stage == "choice3":
        if choice3.lower() == "right":
            return page("You see a little creature in the distance.\nGo near it?",
                        "right_end", ["Yes", "No"])

        elif choice3.lower() == "left":
            return page("You come across a poisonous spider.\n\nGAME OVER.", "end")

        elif choice3.lower() == "straight":
            text = """You come into a room.
You can feel the presence of the magical scroll.
In this room you find 2 chests."""
            return page(text, "choice4", ["Red", "Blue"])

    if stage == "right_end":
        return page("You walk closer...\nYou fall into a magical trap.\nYou hallucinate.\n\nGAME OVER.", "end")

    if stage == "choice4":
        if choice4.lower() == "red":
            text = """You get a gold plated gun with 8 ammos.
You face a one-eyed hyena and shoot it in the eye.

FINALLY
You have the scroll thousands died for.
A new journey begins... 'SECRET VAULT'."""
            return page(text, "end")

        else:
            text = """You get unlimited immunity potion.
But the hyena is unaffected.
You get tired and the hyena kills you.

GAME OVER."""
            return page(text, "end")

    return page("ERROR", "end")


if __name__ == "__main__":
    app.run(debug=True)
