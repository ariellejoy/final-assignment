This code for the Module 14 - Assignment builds on the code used for the last module. Changes and additions have been made to meet the requirements for this current assignment.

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

Once your virtual environment is running, you must ensure that your docker containers are running. Enter the following in the terminal to startup the containers: 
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

To run the e2e, integration, and unit tests, enter the following in the terminal: 
```
pytest
```
This command will run your test files, which will return a complete output with successful tests, as well as any errors/failures that come up. Traceback calls are also helpful to determine how to fix these errors and failed tests. 

A user can also check test coverage through the pytest output! A table will be displayed that shows the overall coverage and what lines do not have any tests covering them. You can better view the code by opening the **index.html** file from the htmlcov folder in the browser.

## Added tests
The testing suite has been updated to include new unit tests to check the added frontend, as well as new e2e tests to check the /register and /login routes.

These tests can be run using the steps outlined above.

If necessary, these specific test files can be run individually to the entire test suite using the following commands: 
```
pytest tests/e2e/test_registration_login.py
```
AND
```
pytest tests/unit/test_frontend.py
```

These tests should all pass as expected. To see additional details append the command with '-v' to see more details. Example: 
```
pytest tests/unit/test_frontend.py
```

# How to do manual checks in OpenAI
Once the docker container is up and running, a user can navigate to the following URL to view their application: 
` 
http://localhost:8000
` 
8000 is the port that we are using for the application.

Update the URL to the following to view the Swagger UI and view the endpoints that live in the backend of the app: 
`
http://localhost:8000/docs
` 

A user would see a different UI with the documentation that has been set up in the main.py file. It should look something like the below screenshot: 
![alt text](image.png)
This can be used to: 
1. Review the available endpoints, required parameters, request headers, + authentication requirements
2. Executre API requests directly through the interface to determine that your APIs are accepting the expected information. Note: If the information/data does not meet requirements, the expected status code will get returned 
3. Validate the responses using the status codes, response payloads, and error messages - these can be compared the the expected results that are displayed and/or knowledge of the codebase

## Link to Docker Hub: 
https://hub.docker.com/repository/docker/ariellejoy/module14-assignment/general