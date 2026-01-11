from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
from models import db, Restaurant, Pizza, RestaurantPizza

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pizzas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/restaurants', methods=['GET'])
def get_restaurants():
    restaurants = Restaurant.query.all()
    return jsonify([r.to_dict() for r in restaurants])

@app.route('/restaurants/<int:id>', methods=['GET'])
def get_restaurant(id):
    restaurant = db.session.get(Restaurant, id)
    if not restaurant:
        return make_response(jsonify({'error': 'Restaurant not found'}), 404)
    restaurant_pizzas = RestaurantPizza.query.filter_by(restaurant_id=id).all()
    data = restaurant.to_dict()
    data['restaurant_pizzas'] = [rp.to_dict() for rp in restaurant_pizzas]
    return jsonify(data)

@app.route('/pizzas', methods=['GET'])
def get_pizzas():
    pizzas = Pizza.query.all()
    return jsonify([p.to_dict() for p in pizzas])

@app.route('/restaurants/<int:id>', methods=['DELETE'])
def delete_restaurant(id):
    restaurant = db.session.get(Restaurant, id)
    if not restaurant:
        return make_response(jsonify({'error': 'Restaurant not found'}), 404)
    db.session.delete(restaurant)
    db.session.commit()
    return jsonify({'message': 'Restaurant deleted successfully'})

@app.route('/restaurant_pizzas', methods=['POST'])
def create_restaurant_pizza():
    data = request.get_json()
    try:
        restaurant_pizza = RestaurantPizza(
            price=data['price'],
            restaurant_id=data['restaurant_id'],
            pizza_id=data['pizza_id']
        )
        db.session.add(restaurant_pizza)
        db.session.commit()
        return jsonify(restaurant_pizza.to_dict()), 201
    except Exception as e:
        return make_response(jsonify({'error': str(e)}), 400)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Seed data
        if not Restaurant.query.first():
            r1 = Restaurant(name="Sottocasa NYC", address="298 Atlantic Ave, Brooklyn, NY 11201")
            r2 = Restaurant(name="PizzArte", address="69 W 55th St, New York, NY 10019")
            db.session.add_all([r1, r2])
            db.session.commit()

        if not Pizza.query.first():
            p1 = Pizza(name="Cheese", ingredients="Dough, Tomato Sauce, Cheese")
            p2 = Pizza(name="Pepperoni", ingredients="Dough, Tomato Sauce, Cheese, Pepperoni")
            db.session.add_all([p1, p2])
            db.session.commit()

    app.run(host='0.0.0.0', port=5555, debug=True)