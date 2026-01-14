from flask import Flask, render_template
from routes.auth import auth
from routes.ml import ml  # Register blueprint here
import config

app = Flask(__name__)
app.secret_key = config.SECRET_KEY

# Static routes
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/banking_fraud")
def banking_fraud():
    return render_template("banking_fraud.html")

@app.route("/casestudies")
def casestudies():
    return render_template("casestudies.html")

@app.route("/contactus")
def contactus():
    return render_template("contactus.html")

@app.route("/detectiontechniques")
def detectiontechniques():
    return render_template("detectiontechniques.html")

@app.route("/detectionwork")
def detectionwork():
    return render_template("detectionwork.html")

@app.route("/ecommerce_fraud")
def ecommerce_fraud():
    return render_template("ecommerce_fraud.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/fraudtypes")
def fraudtypes():
    return render_template("fraudtypes.html")

@app.route("/full_case")
def full_case():
    return render_template("full_case.html")

@app.route("/full_case2")
def full_case2():
    return render_template("full_case2.html")

@app.route("/full_case3")
def full_case3():
    return render_template("full_case3.html")

@app.route("/healthcare_fraud")
def healthcare_fraud():
    return render_template("healthcare_fraud.html")

@app.route("/insurance_fraud")
def insurance_fraud():
    return render_template("insurance_fraud.html")

@app.route("/learnmore")
def learnmore():
    return render_template("learnmore.html")

@app.route("/myform")
def myform():
    return render_template("myform.html")

@app.route("/preventiontips")
def preventiontips():
    return render_template("preventiontips.html")

@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/skimming_ring")
def skimming_ring():
    return render_template("skimming_ring.html")

@app.route("/support")
def support():
    return render_template("support.html")

@app.route("/telecom_fraud")
def telecom_fraud():
    return render_template("telecom_fraud.html")

@app.route("/termsofuse")
def termsofuse():
    return render_template("termsofuse.html")

@app.route("/user_guide")
def user_guide():
    return render_template("user_guide.html")

# Register Blueprints
app.register_blueprint(auth, url_prefix="/auth")
app.register_blueprint(ml, url_prefix="/ml")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5005)
