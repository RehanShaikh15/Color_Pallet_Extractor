from flask import Flask, render_template, request
import numpy as np
from PIL import Image
from matplotlib.colors import to_hex
app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":

        file = request.files['usr_image']
        num = int(request.form.get('num'))
        img = np.array(Image.open(file))

        pixels = img.reshape(-1, 3)
        mask = ~np.all((pixels == [255, 255, 255]) | (pixels == [0, 0, 0]), axis=1)
        pixels = pixels[mask]

        unique_colors, counts = np.unique(pixels, axis=0, return_counts=True)

        top_indices = counts.argsort()[-num:]


        top_colors = unique_colors[top_indices]
        top_hex = [to_hex(color/255) for color in top_colors]
        print("Top colors:", top_hex)

        return render_template("index.html", top_hex=top_hex)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

