def city_country(city, country, population=5000000):
    """返回城市信息"""
    city = city.title()
    country = country.title()
    if population:
        message = f"{city}, {country} - population {population}"
    else:
        message = f"{city}, {country}"
    return message

















