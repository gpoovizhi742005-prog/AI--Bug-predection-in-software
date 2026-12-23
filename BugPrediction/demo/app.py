from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search_case", methods=["POST"])
def search_case():
    case_id = request.form["case_id"]
    #google_url = f"https://www.sci.gov.in/judicial-clerkship/q={case_id}"
    google_url = f"https://www.sci.gov.in/judicial-clerkship"
    return redirect(google_url)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
Explanation
