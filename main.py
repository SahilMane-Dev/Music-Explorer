from flask import Flask, render_template , request
import requests as req

app = Flask(__name__)

def fetch_song(query):
    result = req.get("https://saavn.sumit.co/api/search/songs",
    params={
      "query": query,
      "page": "0",
      "limit": "20"
    }
)
    print("STATUS:", result.status_code)
    print("RESPONSE:", result.text[:200]) 
 
    json_data = result.json()

    songs_data = json_data['data']['results']

    return songs_data


@app.route("/" , methods = ["GET" , "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html")

    elif request.method == "POST":
        query =  request.form['search']
        all_songs = fetch_song(query)

        return render_template("result.html" , songs = all_songs , query = query)
    
@app.route("/result" , methods=["GET" ,"POST"])
def result():
    return render_template("result.html")

@app.route("/about" , methods =["GET" ,"POST"])
def about():
    return render_template("about.html")

@app.route("/contact" , methods =["GET" ,"POST"])
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)