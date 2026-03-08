from flask import Flask, render_template, request

app = Flask(__name__)

# Your original logic variable
COLD_WAR_END = 1989

@app.route("/", methods=["GET", "POST"])
def main_page():
    message = ""
    if request.method == "POST":
        # Get data from the HTML form
        name = request.form.get("userName")
        year = request.form.get("todaysYear")
        
        # Perform your math
        time_passed = int(year) - COLD_WAR_END
        message = f"Greetings {name}! It has been {time_passed} years since 1989."

    # This LINKS the Python data to the HTML template
    return render_template("index.html", result=message)

if __name__ == "__main__":
    app.run(debug=True)