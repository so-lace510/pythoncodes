def make_car(manufacture, model_name, **car_info):
        profile = {}
        profile['manufacturer'] = manufacture
        profile['model'] = model_name 
        for key, value in car_info.items():
            profile[key] = value
        return profile
    