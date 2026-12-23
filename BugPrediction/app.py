from flask import Flask, render_template, request, redirect,session
import pickle
import datetime
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import plotly
import plotly.express as px
import json


app = Flask(__name__)


model = pickle.load(open("model.pkl","rb"))
encoders = pickle.load(open("encoder.pkl","rb"))
target_encoder = pickle.load(open("target_encoder.pkl","rb"))

 
app = Flask(__name__)
app.secret_key = "admin123"


# Admin Login Page
@app.route('/admin')
def admin():
    return render_template("index.html")


# Login Verification
@app.route('/admin_login', methods=['POST'])
def admin_login():

    username = request.form['username']
    password = request.form['password']

    if username == "admin" and password == "admin123":
        session['admin'] = username
        return redirect('/dashboard')

    else:
        return "Invalid Username or Password"


# Admin Dashboard
@app.route('/dashboard')
def dashboard():

    if 'admin' in session:
        return render_template("admin_dashboard.html")

    else:
        return redirect('/admin')


# Logout
@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect('/admin')




@app.route('/predict',methods=['POST'])
def predict():
    bug_category = request.form['bug_category']
    bug_domain = request.form['bug_domain']
    tech_stack = request.form['tech_stack']
    environment = request.form['environment']
    error_code = request.form['error_code']

    cols = ['bug_category','bug_domain','tech_stack','environment','error_code']
    values = [bug_category,bug_domain,tech_stack,environment,error_code]

    encoded=[]

    for i,col in enumerate(cols):
        encoded.append(encoders[col].transform([values[i]])[0])

    prediction = model.predict([encoded])
    severity = target_encoder.inverse_transform(prediction)[0]

    # Create prediction chart
    labels=['Low','Medium','High']
    values=[0,0,0]

    if severity=="Low":
        values[0]=1
    elif severity=="Medium":
        values[1]=1
    else:
        values[2]=1

    plt.figure()
    plt.bar(labels,values)
    plt.title("Bug Severity Prediction")
    plt.savefig("static/prediction_chart.png")
    plt.close()

    # Read dataset
    df = pd.read_csv("bug_dataset.csv")

    # Filter only matching row
    result = df[
        (df["bug_category"]==bug_category) &
        (df["bug_domain"]==bug_domain) &
        (df["tech_stack"]==tech_stack) &
        (df["environment"]==environment) &
        (df["error_code"]==int(error_code))
    ]

    bug = result.to_dict(orient="records")

    return render_template(
        "predict.html",
        prediction_text="Predicted Severity : "+severity,
        chart="prediction_chart.png",
        bug=bug
    )

# ===============================
# HOME PAGE
# ===============================
@app.route('/')
def index():
    return render_template('index.html')



@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/bugsearch')
def case():
    return render_template("bugsearch.html")

@app.route('/dataset')
def dataset():
    df = pd.read_csv("static/bug_dataset1.csv")   # your CSV file
    table = df.to_html(
        classes="table table-striped table-bordered",
        index=False,
        escape=False
    )

    return render_template("dataset.html",table=table)


 


@app.route('/chat')
def chat():
    df = pd.read_csv("bug_dataset.csv")

    # Severity Chart
    severity_chart = px.pie(df,names="severity",title="Bug Severity Distribution")

    # Category Chart
    category_chart = px.bar(df,x="bug_category",title="Bug Category")

    # Domain Chart
    domain_chart = px.bar(df,x="bug_domain",title="Bug Domain")

    # Error Code Chart
    error_chart = px.histogram(df,x="error_code",title="Error Code Frequency")

    severity_graphJSON = json.dumps(severity_chart,cls=plotly.utils.PlotlyJSONEncoder)
    category_graphJSON = json.dumps(category_chart,cls=plotly.utils.PlotlyJSONEncoder)
    domain_graphJSON = json.dumps(domain_chart,cls=plotly.utils.PlotlyJSONEncoder)
    error_graphJSON = json.dumps(error_chart,cls=plotly.utils.PlotlyJSONEncoder)

    return render_template(
    "chat.html",
    severity_graphJSON=severity_graphJSON,
    category_graphJSON=category_graphJSON,
    domain_graphJSON=domain_graphJSON,
    error_graphJSON=error_graphJSON
    )

    


    

 


 
# ===============================
# RUN SERVER
# ===============================
if __name__ == '__main__':
    app.run(debug=True)
