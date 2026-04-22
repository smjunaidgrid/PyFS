from flask import Flask, render_template, request

app = Flask(__name__)

@app.route  ('/')
def home():
    return render_template('input.html')

@app.route('/checkout',methods = ['POST'])
def checkout():
    quantity = request.form.get('quantity')
    return f"You selected {quantity} seats"

if __name__ == '__main__':
    app.run(debug=True)
