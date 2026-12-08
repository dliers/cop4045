# Dynamic inventory listing served with Flask.
# The inventory is loaded from a JSON file and saved back to the file.
# Implements a simple persistent layer.

# Uses a Jijna template to render the HTML code, file name in inventory_page_template.

import json       # for data persistence
from flask import Flask
from flask import render_template
from flask import session, redirect, url_for, request
from markupsafe import escape

app = Flask(__name__)

# Set the secret key to some random bytes. Keep this really secret!
app.secret_key = b'h23rnjk90^21'

# name of the JSON file with the application data (inventory info):
inventory_file_name = "inventory-data.json"

# (does not have to be anyway similar to this script's name:)
# the Jinja template used in this version:
inventory_page_template = "inventory-page-account-tmpl.html"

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

            
# route URL http://server/inventory to this function:
@app.route('/inventory', methods=['GET', 'POST'])
def format_inventory():
    """ Handles web requests to http://.../inventory and displays the inventory data loaded from a file."""
    
    # get the account name, if passed from the browser
    account_name = request.args.get("account", "")
    if not account_name:
        account_name = session.get("account", "default")
 
    # save to session
    session["account"] = account_name
    
    # load the inventory from a file:
    inventory_data = load_cart_data(inventory_file_name)
    
    html_reply = render_template(inventory_page_template, 
                                 application_name=app_name,
                                 inv_data=inventory_data,
                                 account_name=account_name)
    return html_reply
