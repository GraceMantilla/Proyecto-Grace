from flask import Flask, render_template

app = Flask(__name__)

def result_calculate(size, light, device):
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5
    return size * home_coef + light * light_coef + device * devices_coef

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/size")
def size_page():
    return render_template("size.html")

@app.route("/light/<int:size>")
def light_page(size):
    return render_template("light.html", size=size)

@app.route("/electronic/<int:size>/<int:light>")
def electronic_page(size, light):
    return render_template("electronic.html", size=size, light=light)

@app.route("/end/<int:size>/<int:light>/<int:device>")
def end_page(size, light, device):
    result = result_calculate(size, light, device)
    return render_template("end.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)