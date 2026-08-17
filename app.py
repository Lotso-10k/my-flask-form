from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form.get("name")
        message = f"ধন্যবাদ, {name}! তোমার তথ্য জমা হয়েছে।"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>My Form</title>
    </head>

    <body style="font-family:Arial; padding:30px; background:#f5f5f5;">
        <div style="max-width:500px; margin:auto; background:white;
                    padding:25px; border-radius:15px;">
            
            <h2>আমার সুন্দর Form 📝</h2>

            <form method="POST">
                <input name="name" placeholder="তোমার নাম"
                       style="width:100%; padding:12px; margin:10px 0;"
                       required>

                <button type="submit"
                        style="padding:12px 25px;">
                    Submit
                </button>
            </form>

            <p>{message}</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)