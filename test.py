import unittest
from app import app
from models import db, Restaurant, Pizza, RestaurantPizza

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()

    def test_get_restaurants(self):
        with self.app.app_context():
            r = Restaurant(name="Test Restaurant", address="123 Test St")
            db.session.add(r)
            db.session.commit()
        response = self.client.get('/restaurants')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], "Test Restaurant")

    def test_get_restaurant_by_id(self):
        with self.app.app_context():
            r = Restaurant(name="Test Restaurant", address="123 Test St")
            db.session.add(r)
            db.session.commit()
            rid = r.id
        response = self.client.get(f'/restaurants/{rid}')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['name'], "Test Restaurant")

    def test_get_restaurant_not_found(self):
        response = self.client.get('/restaurants/999')
        self.assertEqual(response.status_code, 404)

    def test_get_pizzas(self):
        with self.app.app_context():
            p = Pizza(name="Test Pizza", ingredients="Dough, Sauce")
            db.session.add(p)
            db.session.commit()
        response = self.client.get('/pizzas')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['name'], "Test Pizza")

    def test_delete_restaurant(self):
        with self.app.app_context():
            r = Restaurant(name="Test Restaurant", address="123 Test St")
            db.session.add(r)
            db.session.commit()
            rid = r.id
        response = self.client.delete(f'/restaurants/{rid}')
        self.assertEqual(response.status_code, 200)
        with self.app.app_context():
            self.assertIsNone(Restaurant.query.get(rid))

    def test_create_restaurant_pizza(self):
        with self.app.app_context():
            r = Restaurant(name="Test Restaurant", address="123 Test St")
            p = Pizza(name="Test Pizza", ingredients="Dough, Sauce")
            db.session.add_all([r, p])
            db.session.commit()
            rid = r.id
            pid = p.id
        response = self.client.post('/restaurant_pizzas', json={'restaurant_id': rid, 'pizza_id': pid, 'price': 10.0})
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data['price'], 10.0)

    def test_validation_price_too_low(self):
        with self.app.app_context():
            r = Restaurant(name="Test Restaurant", address="123 Test St")
            p = Pizza(name="Test Pizza", ingredients="Dough, Sauce")
            db.session.add_all([r, p])
            db.session.commit()
            rid = r.id
            pid = p.id
        response = self.client.post('/restaurant_pizzas', json={'restaurant_id': rid, 'pizza_id': pid, 'price': 0.5})
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()