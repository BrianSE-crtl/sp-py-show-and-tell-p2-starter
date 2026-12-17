# Show and Tell template
## Part 0: Project Setup
1. Fork repo (makes a copy in your own account)
2. Clone to your computer
3. Create virtual environment
4. Activate the virtual environment
    - Always create and activate `.venv` **before** installing packages.
> **Check:** Make sure you see `(.venv)` at the beginning of your terminal
5. To install the packages in `requirements.txt`, run this in the terminal: `pip install -r requirements.txt`
6. `flask run` as normal.

## Investigate Project Structure
Part 1: Answer the questions:  
1. Look at `index.html`, what do you think `<ul>` and `<li>` do?
ul represents a list of items and li is singular list item.


2. Where are the images located? Write the path:  
They are located in the static/images folder. 
Opening it will show every individual picture within the folder.


3. Fill in the comments below about what each folder is for:
```text
flask-show-and-tell/
├── app.py              # Flask code for URL routes
├── requirements.txt    # Libraries / Imports for the project
├── static/             # A folder that contains pictures
│   └── images/         # indivdual pictures for Show and Tell
└── templates/          # A folder that stores all HTML files.
    ├── index.html      # My HTML code
    └── mspaulino.html  # Ms. Paulino's HTML code
```

# Part 1: Create routes
TODOs:  
1. In `app.py` add a route for the index page.
2. Add a route for Ms. Paulino's page.
3. `flask --debug run` and test your routes. 
    - When you add `--debug` flag, you can make changes to the Python code without restarting the server!

# Part 2: Add your page!
TODOs:
1. In the templates folder, make a copy of `mspaulino.html` and rename it to your name.
2. Using the same structure from mspaulino.html, add yor content into your html file.
3. Add a link to your page in the `index.html` file.
4. Add a route for your page in `app.py`.
5. Test your links!

# Part 3: Make it look nice
[Add some CSS](https://www.w3schools.com/css/css_intro.asp) to make the website look nicer.