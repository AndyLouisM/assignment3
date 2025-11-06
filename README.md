# Assignment 3 - PostgreSQL CRUD Application

Student: Andy Louis
Student ID: 101299139

## Overview
Python application using psycopg to perform operations on a PostgreSQL students table.

## Files
- `ass1Q1.py` – Main application
- `ass3Q1.sql` – Database schema
- `README.md` – This file

## Setup

1. Install Python 3.8+
2. Install psycopg:
   ```bash
   pip install psycopg[binary]
3. Open ass1Q1.py and find this block, to change user and/or password:

    ```python
    db_params = {
        "host": "localhost",
        "dbname": "Assignment3Q1",
        "user": "postgres",                 # ← change this if you need to
        "password": "your_password_here",   # ← change this if you need to
        "port": "5432"
    }

4. Create the database in pgAdmin:

    ```sql
    CREATE DATABASE "Assignment3Q1";

5. Run the "Q1" schema once (and only once) in pgAdmin, by pasting the code of the ass3Q1.sql file into the query tool on the Assignment3Q1 database.

6. Run the application
    ```python
    python ass1Q1.py

## Video Demonstration
Here is a link to a video demonstration of this project:
https://youtu.be/QiaeV_PpLcg
