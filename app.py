from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__, template_folder='.')

# --- Main site routes ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/en")
def home_en():
    return render_template("en/index.html")

@app.route("/egyeni")
def egyeni():
    return render_template("egyeni/index.html")

@app.route("/individual")
def individual():
    return render_template("individual/index.html")

@app.route("/trening/")
def trening():
    return render_template("trening/index.html")

@app.route("/group")
def group():
    return render_template("group/index.html")

@app.route("/sportpszichologia")
def sportpszichologia():
    return render_template("sportpszichologia/index.html")

@app.route("/sportpsychology")
def sportpsychology():
    return render_template("sportpsychology/index.html")

@app.route("/diagnosztika")
def diagnosztika():
    return render_template("diagnosztika/index.html")

@app.route("/diagnostic")
def diagnostic():
    return render_template("diagnostic/index.html")

@app.route("/coaching")
def coaching():
    return render_template("coaching/index.html")

@app.route("/coaching_en")
def coaching_en():
    return render_template("coaching_en/index.html")

@app.route("/csalad")
def csalad():
    return render_template("csalad/index.html")

@app.route("/family")
def family():
    return render_template("family/index.html")

@app.route("/podcast")
def podcast():
    return render_template("podcast/index.html")

@app.route("/kapcsolat")
def kapcsolat():
    return render_template("kapcsolat/index.html")

@app.route("/contact")
def contact():
    return render_template("contact/index.html")

@app.route("/kerdoiv")
def kerdoiv_index():
    return render_template("kerdoiv/index.html")

@app.route("/questionnaire")
def questionnaire_index():
    return render_template("questionnaire/index.html")

@app.route("/sporttudomany")
def sporttudomany_index():
    return render_template("sporttudomany/index.html")

@app.route("/sportscience")
def sportscience_index():
    return render_template("sportscience/index.html")

@app.route("/adatvedelem")
def adatvedelem_index():
    return render_template("adatvedelem/index.html")

@app.route("/sporttudomany/wellness.html")
def wellness_index():
    return render_template("sporttudomany/wellness.html")

@app.route("/sporttudomany/tehetseg.html")
def tehetseg_index():
    return render_template("sporttudomany/tehetseg.html")

@app.route("/sporttudomany/performance-hu.html")
def performancehu_index():
    return render_template("sporttudomany/performance-hu.html")

@app.route("/sporttudomany/workshopok.html")
def workshopok_index():
    return render_template("sporttudomany/workshopok.html")

@app.route("/sportscience/wellness-en.html")
def wellnessen_index():
    return render_template("sportscience/wellness-en.html")

@app.route("/sportscience/talent-id.html")
def talentid_index():
    return render_template("sportscience/talent-id.html")

@app.route("/sportscience/performance.html")
def performance_index():
    return render_template("sportscience/performance.html")

@app.route("/sportscience/workshops.html")
def workshops_index():
    return render_template("sportscience/workshops.html")

@app.route("/szuloi-zona")
def szuloizona_index():
    return render_template("szuloi-zona/index.html")

@app.route("/kereses")
def kereses():
    return render_template("kereses/index.html")

@app.route("/search")
def search():
    return render_template("search/index.html")

@app.route("/vegzettsegek")
def vegzettsegek():
    return render_template("vegzettsegek/index.html")

@app.route("/qualifications")
def qualifications():
    return render_template("qualifications/index.html")


TOOLS_DIR = os.path.join(app.root_path, "tools")


@app.route("/tools")
@app.route("/tools/")
def tools():
    return send_from_directory(TOOLS_DIR, "index.html")


@app.route("/tools/<path:module>/")
def tools_module(module):
    return send_from_directory(
        TOOLS_DIR,
        f"{module}/index.html"
    )

@app.route("/tools/<path:filename>")
def tools_files(filename):
    return send_from_directory(TOOLS_DIR, filename)

# --- Run ---
if __name__ == "__main__":
    app.run(debug=True)
