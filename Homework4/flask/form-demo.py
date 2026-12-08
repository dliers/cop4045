# Demo for forms and reading form data using the request.args object

from flask import Flask
from flask import request

app = Flask(__name__)

# route URL http://server/studentform to this function:
@app.route('/studentform', methods=["GET", "POST"])
def process_form():
    # to keep it simple return simple text:
    # The request.args object is an immutable dict type of object. Use it with get().        
    name = request.args.get('name', "")   # the 2nd argument is the default value
    address = request.args.get('address', '')
    comment = request.args.get('comment', '')
    program_UG = request.args.get('program', '')

    reply_msg = "The user entered: \n\tname={}\naddress={}\ncomment={}\nprogram={}".format(
        name, address, comment, program_UG)
                    
    return reply_msg

