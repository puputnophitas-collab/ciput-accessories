from flask import Flask, render_template

app = Flask(__name__)

# =========================
# PRODUK UNTUK HOME
# =========================

products = [
    {"name":"Lotso","price":"8.000","img":"images/A.jpg"},
    {"name":"Pink Puff","price":"7.000","img":"images/B.jpg"},
    {"name":"Cinnamoroll","price":"7.000","img":"images/C.jpg"},
    {"name":"Soft Rose","price":"8.000","img":"images/D.jpg"},

    {"name":"Dreamy Beads","price":"5.000","img":"images/cute1.jpg"},
    {"name":"Rosy Bloom","price":"5.000","img":"images/cute2.jpg"},
    {"name":"Pink Beads","price":"5.000","img":"images/cute3.jpg"},
    {"name":"Sweet Couple","price":"10.000","img":"images/couple.jpg"}
]


# =========================
# PRODUK UNTUK SHOP
# =========================

shop_categories = [

    # =========================
    # GELANG
    # =========================
    {
        "name": "💗 Gelang",
        "products": [

            {"name":"Dreamy Beads","price":"5.000","img":"images/cute1.jpg"},
            {"name":"Rosy Bloom","price":"5.000","img":"images/cute2.jpg"},
            {"name":"Pink Beads","price":"5.000","img":"images/cute3.jpg"},
            {"name":"Tiny Blossom","price":"5.000","img":"images/animasi.jpg"},
            {"name":"Kuromi Beads","price":"5.000","img":"images/GKuromi.jpg"},
            {"name":"Angel","price":"5.000","img":"images/love1.jpg"},
            {"name":"Sweet Clover","price":"5.000","img":"images/love2.jpg"},
            {"name":"Sakura Beads","price":"5.000","img":"images/love3.jpg"},
            {"name":"Redvelvet","price":"5.000","img":"images/love4.jpg"},
            {"name":"Bublegum","price":"5.000","img":"images/love5.jpg"},
            {"name":"Pinkea","price":"5.000","img":"images/P1.jpg"},
            {"name":"Rosabelle","price":"5.000","img":"images/P2.jpg"},
            {"name":"Blushie","price":"5.000","img":"images/P3.jpg"},
            {"name":"Pinky Pop","price":"5.000","img":"images/P4.jpg"},
            {"name":"Bubble Pink","price":"5.000","img":"images/P5.jpg"},
            {"name":"Soft Rose","price":"5.000","img":"images/P6.jpg"},
            {"name":"Jelly Pink","price":"5.000","img":"images/P7.jpg"},
            {"name":"Bluebell","price":"5.000","img":"images/B1.jpg"},
            {"name":"Blue Dream","price":"5.000","img":"images/B2.jpg"},
            {"name":"Baby Blue","price":"5.000","img":"images/B3.jpg"},
            {"name":"Blueberry","price":"5.000","img":"images/B4.jpg"},
            {"name":"Ocean","price":"5.000","img":"images/B5.jpg"},
            {"name":"Sky Beads","price":"5.000","img":"images/B6.jpg"},
            {"name":"Sea Of You","price":"5.000","img":"images/B7.jpg"},
            {"name":"Aquamarine","price":"5.000","img":"images/B8.jpg"},
            {"name":"Cloudy Blue","price":"5.000","img":"images/B9.jpg"},
            {"name":"Blue Darling","price":"5.000","img":"images/B10.jpg"},
            {"name":"Sky Love","price":"5.000","img":"images/B11.jpg"},
            {"name":"Lavender","price":"5.000","img":"images/U1.jpg"},
            {"name":"Violet","price":"5.000","img":"images/U2.jpg"},
            {"name":"Purple Dream","price":"5.000","img":"images/U3.jpg"},
            {"name":"Sweet Lilac","price":"5.000","img":"images/U4.jpg"},
            {"name":"Berry Purple","price":"5.000","img":"images/U5.jpg"},
            {"name":"Grape Jelly","price":"5.000","img":"images/U6.jpg"},
            {"name":"Little Daisy","price":"5.000","img":"images/K1.jpg"},
            {"name":"Mini Love","price":"5.000","img":"images/K2.jpg"},
            {"name":"Tiny Rose","price":"5.000","img":"images/K3.jpg"},
            {"name":"Mini Kiss","price":"5.000","img":"images/K4.jpg"},
            {"name":"Tiny Heart","price":"5.000","img":"images/K5.jpg"},
            {"name":"Miny Dream","price":"5.000","img":"images/K6.jpg"},
            {"name":"Sweet Couple","price":"10.000","img":"images/couple.jpg"},
            {"name":"Salt & Pepper","price":"5.000","img":"images/G1.jpg"},
            {"name":"Moon & Shadow","price":"5.000","img":"images/G3.jpg"},
            {"name":"Panda Pair","price":"5.000","img":"images/G4.jpg"},
            {"name":"Noir Love","price":"5.000","img":"images/G5.jpg"},
            {"name":"Midnight","price":"5.000","img":"images/G6.jpg"},
            {"name":"Black Pepper","price":"5.000","img":"images/G7.jpg"},
            {"name":"Salty","price":"5.000","img":"images/G8.jpg"},
            {"name":"Yinloop","price":"5.000","img":"images/G9.jpg"},
            {"name":"Monochrome","price":"5.000","img":"images/G10.jpg"},
            {"name":"Darlight","price":"5.000","img":"images/G11.jpg"},
            {"name":"Snowy Shade","price":"5.000","img":"images/G12.jpg"}

            # TAMBAHKAN GELANG BARU DI SINI
            # {"name":"Nama Produk","price":"7.000","img":"images/nama.jpg"},

        ]
    },

    # =========================
    # STRAP PHONE
    # =========================
    {
        "name": "📱 Strap Phone",
        "products": [

            {"name":"Lotso","price":"8.000","img":"images/A.jpg"},
            {"name":"Pink Puff","price":"7.000","img":"images/B.jpg"},
            {"name":"Cinnamoroll","price":"7.000","img":"images/C.jpg"},
            {"name":"Soft Rose","price":"8.000","img":"images/D.jpg"},
            {"name":"Lovely Loop","price":"8.000","img":"images/E.jpg"},
            {"name":"Sweet Charm","price":"8.000","img":"images/F.jpg"},
            {"name":"Tiny Love","price":"5.000","img":"images/G.jpg"},
            {"name":"Dreamy Loop","price":"5.000","img":"images/H.jpg"},
            {"name":"Little Wish","price":"5.000","img":"images/I.jpg"},
            {"name":"Cupid Charm","price":"5.000","img":"images/J.jpg"},
            {"name":"Honey Loop","price":"5.000","img":"images/K.jpg"},
            {"name":"Dainty Love","price":"5.000","img":"images/L.jpg"},
            {"name":"Pretty Loop","price":"5.000","img":"images/M.jpg"},
            {"name":"Darling Strap","price":"5.000","img":"images/N.jpg"},
            {"name":"Baby Charm","price":"5.000","img":"images/O.jpg"},
            {"name":"Love String","price":"5.000","img":"images/P.jpg"},
            {"name":"Tiny Darling","price":"5.000","img":"images/Q.jpg"},
            {"name":"Magic Loop","price":"5.000","img":"images/R.jpg"},
            {"name":"Cutie Charm","price":"5.000","img":"images/S.jpg"},
            {"name":"Lucky Love","price":"5.000","img":"images/T.jpg"},
            {"name":"Angel String","price":"5.000","img":"images/V.jpg"},
            {"name":"Littele Angel","price":"5.000","img":"images/W.jpg"},
            {"name":"Cozy Love","price":"5.000","img":"images/X.jpg"},
            {"name":"Wish String","price":"5.000","img":"images/Y.jpg"},
            {"name":"Secret Love","price":"8.000","img":"images/Z.jpg"},
            {"name":"Moon Charm","price":"5.000","img":"images/A1.jpg"},
            {"name":"Soul Charm","price":"5.000","img":"images/A2.jpg"},
            {"name":"Love Link","price":"5.000","img":"images/A3.jpg"},
            {"name":"Swet Bond","price":"5.000","img":"images/A4.jpg"},
            {"name":"Sweetheart","price":"5.000","img":"images/A5.jpg"},
            {"name":"Mellow Kiss","price":"8.000","img":"images/A6.jpg"},
            {"name":"Lullaby","price":"5.000","img":"images/A7.jpg"},
            
            # TAMBAHKAN STRAP PHONE BARU DI SINI
            # {"name":"Nama Strap","price":"10.000","img":"images/nama.jpg"},

        ]
    },


    # =========================
    # RINGS
    # =========================
    {
        "name": "💍 Rings",
        "products": [

            {"name":"Cute Ring","price":"1.000","img":"images/rings.jpg"}

            # TAMBAHKAN RING BARU DI SINI
            # {"name":"Nama Ring","price":"6.000","img":"images/nama.jpg"},

        ]
    },

    # =========================
    # CUSTOM
    # =========================
    {
        "name": "🎀 Custom",
        "products": [

            {"name":"Custom Beads","price":"10.000","img":"images/couple.jpg"},
            {"name":"Custom Strap","price":"8.000","img":"images/A.jpg"}

            # TAMBAHKAN PRODUK CUSTOM BARU DI SINI
            # {"name":"Custom Baru","price":"15.000","img":"images/nama.jpg"},

        ]
    }

]


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("index.html", products=products)


# =========================
# SHOP
# =========================

@app.route("/shop")
def shop():
    return render_template("shop.html", categories=shop_categories)


# =========================
# CUSTOM
# =========================

@app.route("/custom")
def custom():
    return render_template("custom.html")


# =========================
# ABOUT
# =========================

@app.route("/about")
def about():
    return render_template("about.html")


# =========================
# CONTACT
# =========================

@app.route("/contact")
def contact():
    return render_template("contact.html")


# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)
