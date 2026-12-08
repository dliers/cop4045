# Static inventory listing served with Flask.
# very little formatting

from flask import Flask
app = Flask(__name__)

@app.route('/inventory')
def format_inventory():
    return """
<!doctype html>
<html>
    <head>
        <title>The COP4045 Smartphone Store</title>
    </head>
    
    <body>
        <h1>The COP4045 Smartphone Store</h1>
            <p>
                Here is our current inventory:
            </p>
            <p>
                Apple iPhone SE, $399, 13 in stock
            </p>
            <p>
                Apple iPhone 11 Pro, $999, 4 in stock
            </p>
            <p>
                Google Pixel 4, $499, 8 in stock
            </p>
            <p>
                Samsung Galaxy S20, $999, 9 in stock
            </p>
    </body>
</html>
"""
