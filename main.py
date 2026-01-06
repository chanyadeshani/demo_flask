from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration (creates a wild_coffee.db file)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///wild_coffee.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --- Database Model ---
class Coffee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    price = db.Column(db.Float, nullable=False)
    # 'wild_factor' measures how crazy the drink is (1-10)
    wild_factor = db.Column(db.Integer, default=5)

    def __repr__(self):
        return f'<Coffee {self.name}>'


# --- Routes ---

@app.route('/')
def index():
    # Fetch all coffees from the database
    coffees = Coffee.query.all()
    return render_template('index.html', coffees=coffees)


@app.route('/add', methods=['GET', 'POST'])
def add_coffee():
    if request.method == 'POST':
        # Get data from form
        name = request.form['name']
        desc = request.form['description']
        price = request.form['price']
        wild_factor = request.form['wild_factor']

        # Create new Coffee object
        new_coffee = Coffee(name=name, description=desc, price=price, wild_factor=wild_factor)

        # Save to DB
        db.session.add(new_coffee)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add.html')


@app.route('/delete/<int:id>')
def delete_coffee(id):
    coffee_to_delete = Coffee.query.get_or_404(id)

    try:
        db.session.delete(coffee_to_delete)
        db.session.commit()
        return redirect(url_for('index'))
    except:
        return "There was a problem deleting that coffee."


# Create the database tables if they don't exist
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)