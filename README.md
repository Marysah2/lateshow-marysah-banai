# Pizza Restaurants App

A Flask-based web application for managing restaurants and their pizza offerings.

## Features

- View list of restaurants and pizzas
- Add pizza offerings to restaurants
- Delete restaurants
- RESTful API for backend operations

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   python app.py
   ```

3. Open your browser and go to `http://localhost:5555` to access the frontend.

## API Endpoints

- `GET /restaurants` - List all restaurants
- `GET /restaurants/<id>` - Get restaurant details with pizzas
- `GET /pizzas` - List all pizzas
- `DELETE /restaurants/<id>` - Delete a restaurant
- `POST /restaurant_pizzas` - Add a pizza to a restaurant (JSON: {restaurant_id, pizza_id, price})

## Testing

Run the unit tests:
```
python test.py
```

## Troubleshooting

- Ensure Flask and SQLAlchemy are installed.
- If the server doesn't start, check for port 5555 conflicts.
- Database is SQLite (`pizzas.db`), created automatically on first run.