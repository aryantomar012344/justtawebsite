from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")

def home():
    return render_template("index.html")

@app.route('/<page>')
def show_page(page):
    try:
        return render_template(f"{page}.html")
    except:
        return "page not found", 404

if __name__ == "__main__":
    app.run(port=8000,debug=True)
