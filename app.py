from flask import Flask, request, render_template

app = Flask(__name__)

qa = {
    "စပါး": "စပါးစိုက်ရာမှာ ရေကို မှန်ကန်စွာ ထိန်းပေးရပါမယ်။",
    "ပိုး": "ပိုးကျလျှင် လယ်ယာဦးစီးဌာန အကြံပြုဆေး သုံးပါ။",
    "မြေသြဇာ": "NPK သြဇာကို မိုးရာသီမတိုင်ခင် သုံးပါ။"
}

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""
    if request.method == "POST":
        q = request.form["question"]
        for k in qa:
            if k in q:
                answer = qa[k]
    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
