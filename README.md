# CS 340 Portfolio: Grazioso Salvare Dashboard

This repository has my final work from CS 340, a dashboard for the rescue dog training company Grazioso Salvare.

## Files

- ProjectTwoDashboard.ipynb: the dashboard code (Dash, MongoDB, a data table, a pie chart, and a map)
- CRUD_Python_Module.py: my Project One module that connects Python to MongoDB
- CS340_Project_Two_README.docx: the project README with screenshots, tools used, steps, and challenges

## Reflection

### How do I write programs that are maintainable, readable, and adaptable?

I try to keep each piece of code in one place and give it one job. The CRUD module is the best example. All of the MongoDB code lives in one class, so the dashboard never writes database code itself. It just calls read with a query. That helped a lot in Project Two. When the dashboard had a problem, I knew right away whether it was in the database code or the dashboard code, and I never had to copy database logic into the dashboard. I also use clear names and comments, so I can come back to the code later and still understand it. The same module can be reused for other projects that use MongoDB. If I need a different database or collection, I only have to change the connection settings, and I could add more methods to it for things like counting or aggregation.

### How do I approach a problem as a computer scientist?

I start by figuring out exactly what the client needs, and then I break it into small steps I can test. For Grazioso Salvare, I read the specifications first, then got the unfiltered table working, then wrote and tested one filter query at a time, and only then added the charts. This project was different from earlier classes because the pieces had to work together: the database, the Python module, and the web dashboard. A bug could be in any of them, so I had to test each part by itself. In the future, for another client, I would ask what questions they need the data to answer, design the database around those questions, test the queries first, and add indexes where queries are slow. I would also test with real data early, because the real data had things my practice data did not, like mixed breeds and missing values.

### What do computer scientists do, and why does it matter?

Computer scientists solve problems with software, and a big part of that is turning messy data and a client's needs into something people can actually use. Here, the shelter data was just a big pile of records. The dashboard turns it into a few clicks that show which dogs fit water rescue, mountain rescue, or disaster rescue and where they are. This helps Grazioso Salvare because they spend less time searching through records and more time training dogs that can save people. It matters beyond this one company, because good tools help people make better decisions faster.
