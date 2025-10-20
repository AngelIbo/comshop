from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', shop_name="TechNest Com Shop")

@app.route('/products')
def products():
    return render_template('products.html', shop_name="TechNest Com Shop")

@app.route('/contact')
def contact():
    return render_template('contact.html', shop_name="TechNest Com Shop")

if __name__ == '__main__':
    app.run(debug=True)
