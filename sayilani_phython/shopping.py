mamushop = [{'item':'floor', 'price':100, 'inventory':250},
            {'item':'sugar', 'price':180, 'inventory':500},
            {'item':'rice', 'price':300, 'inventory':500},
            {'item':'oil', 'price':500, 'inventory':1000},
            {'item':'ghee', 'price':500, 'inventory':500},
            {'item':'tea', 'price':400, 'inventory':100},
            {'item':'soap', 'price':200, 'inventory':50},
            {'item':'salt', 'price':50, 'inventory':100}]


def shopping():
    cart = {}
    while True:
        item_name = input("Enter the item you want to buy or press q to exit:").lower()
        if item_name == "q":            
            break
        else:
            for a in mamushop:
                if a['item']==item_name:
                    if item_name in cart.keys():
                        print("Already added in cart")
                    else:
                        print(f"{item_name} {a['price']} ka hy")
                        quantity = float(input("Kitna chahye hy?"))
                        if a['inventory'] >= quantity:
                            cart[item_name] = a['price'] * quantity
                            a['inventory'] -=quantity
                        else:
                            print(f"{item_name} itna nahi hy ")  
    generate_bill(cart)




def generate_bill(cart):
    net = total(cart)
    tax = apply_tax(net)
    dis = apply_disscount(net)
    for item, price in cart.items():
        print(f"{item}: {price} PKR")
    print(f'''
Total Amount      : {net} PKR
Applied Discount  : {dis} PKR
Tax Applied       : {tax} PKR
Amount to Pay     : {(net + tax - dis)} PKR
    ''')



def total (cart):
    total_amu = sum(cart.values())
    return total_amu



def apply_disscount(total_amu):
    if total_amu >=50000:
        dis = total_amu*.10
    elif total_amu >=25000:
        dis = total_amu*.05
    elif total_amu >=10000:
        dis = total_amu*.01
    else:
         dis = total_amu*0
    return dis



def apply_tax(total_amu):
     if total_amu >=50000:
         tax = total_amu*.05
         
     elif total_amu >=25000:
         tax = total_amu*.025
     elif total_amu >=10000:
         
         tax = total_amu*.001
     else:
         tax = total_amu*0     
     return tax