# Tailwebs
Created a Secure, logic driven teacher portal using Django without using built in Django authentication.

## overview
    created project for logic driven teacher portal without using ang django builtin authentications system where the students can be managed by the logged in users.
    This project has custom logic for password hashing , login and creating sessions and manually handling them and it has featuers for managing students like inline edit and inline deleting. 


## setup instructions:
    install virtual enviornment:

        pip install virtualenv

    create virtual enviornment and activatition of virtual enviornment:

        virtualenv myvenv
        myvenv\scripts\activate

    installing django:

        pip install django

    creation of project:

        django-admin startproject teacher

    creaction of app:

        py manage.py startapp student

    creaction of templates:

        mkdir templates

    running migrations:

        py manage.py makemigrations
        py manage.py migrate

    running server:

        py manage.py runserver


## list of featuers

    Authentication for teachers

        Teacher model with salt and hashed password
        combined password and salt into a new password
        hashed password using SHA-256 newpassword
        custom session handling with cookies and token from Session model 
        manual login and logout without usning functions from django.contrib.auth

    student management 

        created a table to view all students in home page
        included inline editing of marks with the server-side validations
        included inline deletion
        adding student into Student model
            if student is existed adding marks and rejecting if marks are morethan 100
            adding the changes made into Aduitlog model
            if student is not found created a new object in Student model

## security considerations

        passwords are stored after hashing along with salt never stored as plain text
        to prevent XSS attacks added httponly=True
        session tokens ared stoed with expiry time in Session model
        marks validations done on server side also
        prevented sql injections by using django ORM

## challanges faced

        implementing login and logout without using builtin django featuers
        manual session management creation
        code modularity
        adding inline updation of marks
        adding inline delete of student
        popup form for adding student 

## approximate time taken

        it took roughly 2 days for entire project which include planning, maintaing code modularity and testing the project with various examples.

## architecture of the project

        outer project
            inner project
                __init__.py
                asgi.py
                settings.py
                urls.py
                wsgi.py

            app 
                migrations folder
                __init__.py
                admin.py
                apps.py
                models.py
                tests.py
                urls.py
                utils.py
                views.py

            manage.py

            templates
                user_login.html
                user_register.html
                home.html

            README file
        







