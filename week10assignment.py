def group_packages(shipment_list):
    dict = {}
    for i in shipment_list:
        city, pac_id, weight = i.split('|')
        if city in dict:
            new_list = dict[city]
            new_list.append((pac_id, int(weight)))
            dict[city] = new_list
        else:
            dict[city] = [(pac_id, int(weight))]    
    return dict        
def calculate_truck_loads(shipping_dict):
    text = ''
    for i, j in shipping_dict.items():
        text += str(i) + ': '
        total_weight = 0
        for package, kilo in j:
            total_weight += kilo
        text += f"{total_weight} kg total\n"    
    return text    
shipment_list = [
    "New York|Box101|50",
    "Chicago|Box102|20",
    "New York|Box103|30",
    "Miami|Box104|15",
    "Chicago|Box105|45",
    "New York|Box106|10"
]
print(calculate_truck_loads(group_packages(shipment_list)))