"""
Example usage of the `Route` class.

This script demonstrates:
- Constructing routes from hashable segments
- Concatenating two routes with the `+` operator
- Iterating over the segments of a route
- Serializing a route to a compact Base64URL string
- Deserializing back into a `Route` object
"""

from pyroute import Route

# Create a route with simple integer and string segments
r1 = Route(1, 2, "3")

# Create another route, including a nested tuple and None
r2 = Route((4, (5,), None), -6)

# Concatenate the two routes using the `+` operator
r3 = r1 + r2

# Iterate over segments in the combined route
for segment in r3:
    print(segment)

# Serialize the route into a compact Base64URL string
print("Serialized:", serial := r3.serialize())

# Deserialize back into a Route instance
print("Route:", Route.deserialize(serial))
