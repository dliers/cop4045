# Dynamic inventory listing served with Flask.
# The inventory is loaded from a JSON file and saved back to the file.
# Implements a simple persistent layer.

import json       # for data persistence
from flask import Flask

app = Flask(__name__)

# name of the JSON file with the application data (inventory info):
inventory_file_name = "inventory-data.json"

app_name = "The COP4045 Smartphone Store"   # the website name/title

def load_cart_data(filename):
    """ Loads inventory from file. For now it returns a list with tuples, one per product.
        This function works regardless of the inventory object format."""
    with open(filename, "r") as fileobj:
        return json.load(fileobj)


def save_cart_data(invobj, filename):
    """ Saves an inventory object to a JSON file with the given name.
        It overwrites the previous content.
        This function works regardless of the inventory object format."""
    with open(filename, "w") as fileobj:
        return json.dump(invobj, fileobj, indent=4)


def format_inventory_item(name, price, stock):
    """ Returns an HTML string that represents one item as an HTML row."""
    return """         <tr>
                           <td>{}</td>
                           <td style='text-align: right;'>${}</td>
                           <td style='text-align: right;'>{}</td>
                        </tr>""".format(name, price, stock) 


def html_inventory_table(inventory_str):
    """ Returns the formatted HTML code for the inventry table. """
    return """
        <table border='1'>
            <tr>
                <th style="width:200px;">Product Name</th>
                <th style="width:80px;">Price</th>
                <th style="width:100px;">Qty in Stock</th>
            </tr>
            """ + inventory_str + "\n</table>"    


def html_inventory(application_name, table_str):
    """ Return the inventory HTML going back to the web client."""
    return """
        <!doctype html>
            <html>
                <head>
                    <title>""" + application_name + """</title>
                </head>                            
                <body>
                    <h1>""" + application_name + """</h1>
                    <p>Here is our current inventory:</p>
                """ + table_str + \
                        """
                </body>
            </html>
            """
            
            
# route URL http://server/inventory to this function:
@app.route('/inventory')
def format_inventory():
    """ Handles web requests to http://.../inventory and displays the inventory data loaded from a file."""
    # load the inventory from a file:
    inventory_data = load_cart_data(inventory_file_name )
    
    # generate a list of formatted strings, one per product, placed in a table row (<tr>):
    inventory_items = [format_inventory_item(name, price, stock)
                           for (name, price, stock) in inventory_data]
    
    # join with a newline separator:
    inventory_str = "\n".join(inventory_items)     # HTML for the inventory rows
    table_str = html_inventory_table(inventory_str)   # HTML for the table
                    
    html_reply = html_inventory(app_name, table_str)  # entire HTML reply

    ### if we make changes then save the revised inventory data to the same file:
    ### save_cart_data(inventory_data, data_file_name)
    ### CAUTION: data will become inconsistent or will be lost in case of concurrent requests
    return html_reply
