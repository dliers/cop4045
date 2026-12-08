# example with template
from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route('/gods-family')
def gods_family():
    god_name = "Thor"
    
    # the entire family:
    family = [{"name": "Loki", "role": "stepbrother"},
              {"name": "Gaea", "role": "mother"},
              {"name": "Odin", "role": "father"},
              {"name": "Thor", "role": "self"}]
    
    # let's get a sequence with everyone except Thor:
    thors_relatives = filter(lambda god: god["name"] != "Thor", family)
    
    # render the template (from the /templates directory) to HTML:
    return render_template('gods-family-tmpl.html', title=god_name + "'s Power Family", 
                           god_name="Thor", relatives=thors_relatives)
