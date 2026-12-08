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
sc_file_name = "shopping-cart-data.json"

# the Jinja templates used in this version:
inventory_page_template = "inventory-cart-tmpl.html"

app_name = "The COP4045 Smartphone Store"   # the website name/title

def load_cart_data(filename):
    """ Loads inventory&cart dictionary from JSON file. """
    with open(filename, "r") as fileobj:
        return json.load(fileobj)


def save_cart_data(sc_data, filename):
    """ Saves a dictionary with inventory and carts to a JSON file with the given name.
        It overwrites the previous content."""
    with open(filename, "w") as fileobj:
        return json.dump(sc_data, fileobj, indent=4)


def update_cart_from_inventory_req(inv_dict, prev_cart_dict, reqobj):
    """ Determine revised cart info using the inventory, the prior cart info (if any)
        and parameters from the HTTP request.
        Enforce quantity constraints.
        Returns updated cart dictionary."""
    updated_cart_dict = prev_cart_dict.copy()
    if len(reqobj.args) > 1:   # it has productID=qty pairs passed as arguments        
        for param_name in reqobj.args:
            if (param_name != "account") and (param_name in inv_dict):
                prod_id = param_name
                # iterate through product_id=quantity list
                try:
                    qty = int(reqobj.args[prod_id])
                    if 0 <= qty <= inv_dict[prod_id][2]:
                        updated_cart_dict[prod_id] = qty
                    else:
                        # TODO: notify user quantity exceeds inventory stock
                        pass    # ignore error in this version
                except KeyError:
                    # invalid product ID - TODO: bad form data, notify the user?
                    pass    
                except ValueError:
                    # invalid quantity string, not an int, ignore
                    pass    
    return updated_cart_dict


def cart_total(cart_dict, inv_dict):
    """ Return the total price of all products from this cart."""
    return sum(inv_dict[prod_id][1] * cart_dict[prod_id] for prod_id in cart_dict)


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
    
    # load the shopping cart dictionary from the local file:
    all_data_dict = load_cart_data(sc_file_name)
    
    inventory_dict = all_data_dict["inventory"]
    carts_dict = all_data_dict["carts"]

    # get this buyer's cart dictionary. If missing, create a new one:    
    prev_buyer_cart_dict = carts_dict.get(account_name, dict())
    
    # access the URL query parameters and, if present, update the cart object
    revised_cart_dict = update_cart_from_inventory_req(inventory_dict, prev_buyer_cart_dict, request)
    
    # update this user's cart object:
    carts_dict[account_name] = revised_cart_dict
    
    save_cart_data(all_data_dict, sc_file_name)
    
    cart_total_price = cart_total(revised_cart_dict, inventory_dict)    
    
    # also list a link to delete the cart entirely:
    emptycart_url = url_for("empty_cart", account=account_name)
    
    html_reply = render_template(inventory_page_template, 
                                 application_name=app_name,
                                 inv_data=inventory_dict,
                                 cart_data=revised_cart_dict,   
                                 cart_price=cart_total_price,
                                 account_name=account_name,
                                 emptycarturl=emptycart_url
                                 )
    
    return html_reply

# handles cart empty operation
# uses a "variable section" in the URL with the account name:
    
@app.route('/emptycart/<account>', methods=['GET'])
def empty_cart(account):
    """ Delete the cart and remove session information for this account."""
    session.pop(account, "")     # clear the session object
    
    # load the shopping cart dictionary from the local file:
    all_data_dict = load_cart_data(sc_file_name)
    
    carts_dict = all_data_dict["carts"]
    carts_dict.pop(account, None)      # delete this account's dictionary entry

    # save the revised data back to file:    
    save_cart_data(all_data_dict, sc_file_name)
    
    inv_url = url_for("format_inventory")    # also list the link to the inventory
    return """
<!doctype html>
<html>
    <head>
        <title>""" + app_name + """</title>
    </head>                            
    <body>
        <h2>""" + app_name + """</h2>
        <p>""" + account + """'s cart is now empty.</p>
        <p>Check out the <a href='""" + inv_url + """'>inventory</a>.</p>
    </body>
</html>
"""
