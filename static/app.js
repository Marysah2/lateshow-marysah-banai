document.addEventListener('DOMContentLoaded', () => {
    loadRestaurants();
    loadPizzas();
    populateSelects();

    document.getElementById('add-restaurant-pizza-form').addEventListener('submit', addRestaurantPizza);
});

function loadRestaurants() {
    fetch('/restaurants')
        .then(response => response.json())
        .then(data => {
            const list = document.getElementById('restaurants-list');
            list.innerHTML = '';
            data.forEach(restaurant => {
                const li = document.createElement('li');
                li.innerHTML = `
                    <strong>${restaurant.name}</strong> - ${restaurant.address}
                    <button onclick="viewRestaurant(${restaurant.id})">View Details</button>
                    <button onclick="deleteRestaurant(${restaurant.id})">Delete</button>
                `;
                list.appendChild(li);
            });
        });
}

function loadPizzas() {
    fetch('/pizzas')
        .then(response => response.json())
        .then(data => {
            const list = document.getElementById('pizzas-list');
            list.innerHTML = '';
            data.forEach(pizza => {
                const li = document.createElement('li');
                li.innerHTML = `<strong>${pizza.name}</strong> - ${pizza.ingredients}`;
                list.appendChild(li);
            });
        });
}

function populateSelects() {
    fetch('/restaurants')
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById('restaurant-select');
            data.forEach(restaurant => {
                const option = document.createElement('option');
                option.value = restaurant.id;
                option.textContent = restaurant.name;
                select.appendChild(option);
            });
        });

    fetch('/pizzas')
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById('pizza-select');
            data.forEach(pizza => {
                const option = document.createElement('option');
                option.value = pizza.id;
                option.textContent = pizza.name;
                select.appendChild(option);
            });
        });
}

function viewRestaurant(id) {
    fetch(`/restaurants/${id}`)
        .then(response => response.json())
        .then(data => {
            alert(`Restaurant: ${data.name}\nAddress: ${data.address}\nPizzas: ${data.restaurant_pizzas.map(rp => rp.pizza.name + ' ($' + rp.price + ')').join(', ')}`);
        })
        .catch(() => alert('Restaurant not found'));
}

function deleteRestaurant(id) {
    if (confirm('Are you sure you want to delete this restaurant?')) {
        fetch(`/restaurants/${id}`, { method: 'DELETE' })
            .then(response => {
                if (response.ok) {
                    loadRestaurants();
                    populateSelects();
                } else {
                    alert('Error deleting restaurant');
                }
            });
    }
}

function addRestaurantPizza(event) {
    event.preventDefault();
    const restaurantId = document.getElementById('restaurant-select').value;
    const pizzaId = document.getElementById('pizza-select').value;
    const price = document.getElementById('price').value;

    fetch('/restaurant_pizzas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ restaurant_id: parseInt(restaurantId), pizza_id: parseInt(pizzaId), price: parseFloat(price) })
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert('Error: ' + data.error);
        } else {
            alert('Restaurant Pizza added successfully');
            document.getElementById('add-restaurant-pizza-form').reset();
        }
    });
}