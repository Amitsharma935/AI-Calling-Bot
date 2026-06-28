from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse, Gather

app = Flask(__name__)

@app.route("/voice", methods=["GET", "POST"])
def voice():

    response = VoiceResponse()

    gather = Gather(
        num_digits=1,
        action="/menu",
        method="POST"
    )

    gather.say(
        "Welcome to College A I Parent Assistant."
    )

    gather.say(
        "Press 1 for Attendance."
    )

    gather.say(
        "Press 2 for Marks."
    )

    gather.say(
        "Press 3 for Notices."
    )

    gather.say(
        "Press 4 for Profile."
    )

    response.append(gather)

    return str(response)


@app.route("/menu", methods=["GET", "POST"])
def menu():

    digit = request.values.get("Digits")

    response = VoiceResponse()

    if digit == "1":
        response.say(
            "Attendance is ninety two percent."
        )

    elif digit == "2":
        response.say(
            "Python ninety two. DBMS eighty five. Maths eighty eight."
        )

    elif digit == "3":
        response.say(
            "Mid semester exam starts from fifteenth June."
        )

    elif digit == "4":
        response.say(
            "Student Amit Sharma. Branch Computer Science."
        )

    else:
        response.say(
            "Invalid choice."
        )

    return str(response)


if __name__ == "__main__":
    app.run(port=5001, debug=True)