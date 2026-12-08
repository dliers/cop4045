# Dynamic inventory listing served with Flask.
# very little formatting

from flask import Flask
app = Flask(__name__)

app_name = "The COP4045 Smartphone Store"   # the website name/title

# the inventory is stored in a list of tuples (product name, price, count in stock)
inventory_data = [("Apple iPhone SE", 399, 13),
                  ("Apple iPhone 11 Pro", 999, 4),
                  ("Google Pixel 4", 499, 8),
                  ("Samsung Galaxy S20", 999, 9)]

# route URL http://server/inventory to this function:
@app.route('/inventory')
def format_inventory():
    inventory_items = ["<p>{}, ${}, {} in stock</p>".format(name, price, stock) 
                       for (name, price, stock) in inventory_data]
    inventory_str = "\n".join(inventory_items)
    return """
<!doctype html>
<html>
    <head>
        <title>""" + app_name + """</title>
    </head>
    
    <body>
        <h1>""" + app_name + """</h1>
        Here is our current inventory:
        """ + inventory_str + \
     """
    </body>
</html>
"""
    # this function produces the same output as the static version
