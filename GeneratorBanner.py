from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def promo():
    html = '''
    <html>
    <head>
        <title>BALAJI STORES Promo</title>
        <style>
            body {
                margin: 0;
                padding: 0;
                font-family: 'Segoe UI', sans-serif;
                background: url("static/coffee_bg.jpg") no-repeat center center fixed;
                background-size: cover;
                color: white;
                text-align: center;
            }
            .overlay {
                background-color: rgba(0, 0, 0, 0.5);
                padding: 60px 20px;
                display: flex;
                flex-direction: column;
                align-items: center;
            }
            h1 {
                font-size: 48px;
                font-weight: bold;
                margin-bottom: 20px;
            }
            h2 {
                font-size: 24px;
                font-style: italic;
                margin-bottom: 40px;
            }
            p {
                font-size: 20px;
                margin-bottom: 20px;
            }
            .qr-container {
                margin-top: 30px;
            }
            .qr-container img {
                height: 120px;
                border: 3px solid #fff;
                border-radius: 10px;
            }
        </style>
    </head>
    <body>
        <div class="overlay">
            <h1>BALAJI STORES</h1>
            <h2>Trusted by families. Loved by locals.</h2>
            <p>☕ Discover the finest handpicked coffees and essentials — curated for your everyday rituals.</p>
            <p>📍 Visit us today and feel the warmth of community.</p>
            <div class="qr-container">
                <p>📱 Scan the QR code to explore exclusive deals!</p>
                <img src="static/image.png" alt="Scan me">
            </div>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)
