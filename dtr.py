import math

# -------------------- INPUT DATA --------------------

# Depot
depot = (0, 0)

# Orders: id : (pickup_x, pickup_y, drop_x, drop_y, weight)
orders = {
    "O1": (2, 3, 5, 5, 2),
    "O2": (1, 4, 6, 2, 3),
    "O3": (3, 2, 7, 4, 4),
    "O4": (4, 3, 8, 6, 2)
}

# Vehicles: id : (capacity)
vehicles = {
    "V1": 5,
    "V2": 7
}

# -------------------- FUNCTIONS --------------------

# distance calculation
def calculate_distance(a, b):
    return math.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2)

# assign orders to vehicles
def assign_orders(orders, vehicles):
    vehicle_routes = {}
    vehicle_load = {}

    for v in vehicles:
        vehicle_routes[v] = []
        vehicle_load[v] = 0

    for order_id, data in orders.items():
        weight = data[4]

        for v in vehicles:
            if vehicle_load[v] + weight <= vehicles[v]:
                vehicle_routes[v].append(order_id)
                vehicle_load[v] += weight
                break

    return vehicle_routes

# calculate route distance
def calculate_route(vehicle_orders):
    current = depot
    total = 0

    for order_id in vehicle_orders:
        px, py, dx, dy, w = orders[order_id]

        # go to pickup
        total += calculate_distance(current, (px, py))

        # go to drop
        total += calculate_distance((px, py), (dx, dy))

        current = (dx, dy)

    # return to depot
    total += calculate_distance(current, depot)

    return total

# -------------------- MAIN PROGRAM --------------------

print("DTL-RO TRANSPORT SYSTEM\n")

# assign orders
routes = assign_orders(orders, vehicles)

grand_total = 0

# display routes
for v in routes:
    print("Vehicle:", v)
    print("Assigned Orders:", routes[v])

    dist = calculate_route(routes[v])
    print("Distance Travelled:", round(dist, 2))
    print("------------------------")

    grand_total += dist

print("Total Distance for all vehicles:", round(grand_total, 2))
