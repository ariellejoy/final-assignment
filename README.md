*This code is for the Final Project assignment* 
### Link to GitHub repo:
https://github.com/ariellejoy/final-assignment.git
### Link to Docker Hub: 
https://hub.docker.com/repository/docker/ariellejoy/final-assignment/general

# What the code entails
*NEW FEATURES*
The original code we've been working with used 4 main operations as the base of the calculator: addition, subtraction, multiplication, and division. As part of the requirements for the final project, I have introduced *six* new operations that a user can choose from the dropdown as well. 
1. Power
2. Root
3. Modulus
4. Integer Division
5. Percentage
and 
6. Absolute Difference

*NOTE ABOUT ALEMBIC MIGRATIONS* 
For the changes implemented, running migrations was not needed. This is because `type` column is a string.

I have also adapted the styling of the user interface to utilize a green color palette and added some SVGs on different screens for a fun flair. The font was also updated.

I also implemented a new route to revoke tokens upon user logout. This doesn't have any real visuals in the UI, but should occur on the backend and tests have been implemented to ensure that the logic is sound.

# How to run the application
In order to run the application, you will have to ensure that you have the proper virtual environment running. See the below instructions to do so: 
To add a virtual environment, enter the following in the terminal: 

FOR MAC (what I used)-
```
python3 -m venv venv
```
FOR WINDOWS-
```
python -m venv venv 
```

To run the virtual environment: 

FOR MAC (what I used)- 
```
source venv/bin/activate
```
FOR WINDOWS-
``` 
venv\Scripts\activate.bat 
```

To install necessary dependencies, run the following in the terminal: 
```
pip install -r requirements.txt
```
*Note: I ran into a warning that pip will need to be upgraded. This was easy to resolve by running the following in the terminal:* 
```
pip install --upgrade pip 
```

Additionally, the app requires 2 JWT signing keys. These have been set as part of the `test.yml` file for GitHub Actions to run and in `docker-compose.yml`, but these need to be set up in a .env file in the project root in order to run the app and tests directly on your machine. In your new .env file, make sure to include the following: 
```
JWT_SECRET_KEY=insert-your-key-here
JWT_REFRESH_SECRET_KEY=insert-a-different-key-here
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/fastapi_db
REDIS_URL=redis://localhost:6379/0
```
Replace `insert-your-key-here` and `insert-a-different-key-here ` with keys that can be generated using: 
```
python -c "import secrets; print(secrets.token_hex(32))"
```
*Note: the values that are in the workflow and compose file are for testing only and should not be used for the app itself for security purposes*

Once your virtual environment is running and set up accordingly, you must ensure that your docker containers are running. Enter the following in the terminal to startup the containers: 
```
docker compose up --build
```

Confirm that your docker containers have started up accordingly. 

Once your repo is up and running, navigate to *localhost:8000* to reach the web application as it stands. Once the app has loaded, a user should be able to navigate through the different pieces of the application, including: 

- logging in
- registering for the app
- creating calculations
- viewing and editing calculations
- deleting calculations
- logging out when done

# How to run tests locally 
Changes and additions were made to the testing suite to ensure ample amount of coverage for the added Calculation model and schema, as well as for updated packages and dependencies based on security scans in GitHub Actions. Existing test cases were also updated to account for changes made across the code for cleanup and standardization across the app.

In order to run tests, a user will need to ensure that they are running the project in a virtual environment and all requirements + dependencies have been added. See the above instructions under *How to run the application* to add and run the venv.

Before running pytest, make sure that playwright is installed on your machine using the following command:
```
playwright install --with-deps chromium
```

To run the e2e, integration, and unit tests, enter the following in the terminal: 
```
pytest
```
This command will run your test files, which will return a complete output with successful tests, as well as any errors/failures that come up. Traceback calls are also helpful to determine how to fix these errors and failed tests. 

A user can also check test coverage through the pytest output! A table will be displayed that shows the overall coverage and what lines do not have any tests covering them. You can better view the code by opening the **index.html** file from the htmlcov folder in the browser.

## Added tests
For ample test coverage, I updated any existing test cases as needed to ensure that they were not impacted by any code changes I made as part of my efforts to implement the 6 additional operations. I also took care to add test cases specific to these operations to ensure that they were properly integrated and functioned as expected; these test cases also include edge cases.

## How to do manual checks in OpenAPI
Once the docker container is up and running, a user can navigate to the following URL to view their application: 
` 
http://localhost:8000
` 
8000 is the port that we are using for the application.

Update the URL to the following to view the Swagger UI and view the endpoints that live in the backend of the app: 
`
http://localhost:8000/docs
` 
A user would see a different UI with the documentation that has been set up in the main.py file.This can be used to: 
1. Review the available endpoints, required parameters, request headers, + authentication requirements
2. Execute API requests directly through the interface to determine that your APIs are accepting the expected information. Note: If the information/data does not meet requirements, the expected status code will get returned 
3. Validate the responses using the status codes, response payloads, and error messages - these can be compared to the expected results that are displayed and/or knowledge of the codebase

# FINAL REFLECTION 
## Key experiences:
When I saw the requirements for the final, I was really excited to see that one of the new features options was adding a more complex operation to our calculator. I was immediately inspired by the midterm project, that utilized these same 10 operations as part of the REPL workflow. These additional operations were adapted to mimic the existing capabilities of the original 4 so that they accept multiple inputs and are accurately shown within the previews of the view/edit calculations screens. It was really interesting for me to use addition, subtraction, multiplication, and division as the basis of these integrations. Using them as a reference was incredibly helpful and allowed me to use previous module videos to double check that I was understanding what needed to be included and where I could implement any changes based on an operation's specific logic. AI was also super helpful, providing me context that I wasn't able to glean on my own when I ran into issues with syntax or how I was initially implementing the logic.

I also had a lot of fun with updating the frontend. While it was definitely not my strong suit, I really loved getting to play around with the colors and see where I could make changes to how things looked visually on the screen. The green was fun to utilize and it was just as exciting to use AI to help me create SVGs on some of the pages.

As per the rest of the semester, testing continues to be a key part of my experiences when working with code. In this case, it was interesting to see where I could take existing test cases and reimagine them to fit the logic used for the additional operations. It was also important that I make sure any existing test cases *still* passed as expected, otherwise making the necessary changes to get those results. I was also able to go back through my repo to ensure that I was removing redundant and unused code to give myself the cleanest repo possible. 

## Key challenges:
A challenge that I was surprised to run into as I completed this assignment was issues with my environment set up. The first time I tried to get my docker containers and virtual environment up and running, I was immediately met with an error message related to my JWT token secrets. I had some issues with determine exactly what was missing, so AI was able to help me determine that these secrets were not being set correctly. This had direct impacts on how my tests and the application itself ran so I had to make sure I made the following changes: 
1. Set JWT_SECRET_KEY and JWT_REFRESH_SECRET_KEY in my .env
2. Ensure that the same keys were also set up correctly in my `test.yml` file so that GitHub Actions could run the workflows as expected
Once these changes were made, I was able to move forward. 

Another challenge that I ran into was ensuring that my test suite was not impacted by the changes that I was making. As I worked on implementing the additional operations, I was also making tweaks throughout the code to ensure it was as simple as possible,. However, this meant that one-off test cases would fail even when I didn't think they would be impacted. This was not a huge blocker for me, but it did require time to go back and ensure that the tests were aligned with the code and to make the determination on whether the old implementation was actually the better implementation. 