# Dynamic inventory listing served with Flask.
# Inventory data put in a simple HTML table.

from flask import Flask
app = Flask(__name__)

app_name = "The COP4045 Smartphone Store"   # the website name/title

# the inventory is stored in a list of tuples (product name, price, count in stock)
inventory_data = [("Apple iPhone SE", 399, 13),
                  ("Apple iPhone 11 Pro", 999, 4),
                  ("Google Pixel 4", 499, 8),
                  ("Samsung Galaxy S20", 999, 9)]

def format_inventory_item(name, price, stock):
    """ Returns an HTML string that represents one item as an HTML row."""
    return """         <tr>
                           <td>{}</td>
                           <td style='text-align: right;'>${}</td>
                           <td style='text-align: right;'>{}</td>
                        </tr>""".format(name, price, stock) 


# route URL http://server/inventory to this function:
@app.route('/inventory')
def format_inventory():
    # generate a list of formatted strings, one per product, placed in a table row (<tr>):
    inventory_items = [format_inventory_item(name, price, stock)
                           for (name, price, stock) in inventory_data]
    
    # join with a newline separator:
    inventory_str = "\n".join(inventory_items)
    table_str = """
        <table border='1'>
            <tr>
                <th style="width:200px;">Product Name</th>
                <th style="width:80px;">Price</th>
                <th style="width:100px;">Qty in Stock</th>
            </tr>
            """ + inventory_str + "\n</table>"    
                    
    return """
<!doctype html>
<html>
    <head>
        <title>""" + app_name + """</title>
    </head>
    
    <body>
        <h1>""" + app_name + """</h1>
        <p>Here is our current inventory:</p>
        """ + table_str + \
     """
    </body>
</html>
"""
