import geocoder

city = geocoder.arcgis("Иркутск")
latitude = city.json['lat']
longitude = city.json['lng']
print(latitude, longitude)
