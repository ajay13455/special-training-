cities = ["delhi","mumbai","bhopal","banglore","goa","sagar","indore","vidisha"]

print("First four cities", cities[:4] )

print("First four cities", cities[-4:] )

cities.append("Ahmedabad")

print("After adding:", cities)

cities.pop(0)
print("After removing first city:", cities)

city_tuple = tuple(cities)
print("Tuple:",city_tuple)


