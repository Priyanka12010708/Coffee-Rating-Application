# Coffee Rating Application

A full-stack coffee voting application built with Python Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Displays a collection of coffee varieties.
- Allows users to vote for their favourite coffee.
- Stores votes permanently in an SQLite database.
- Updates vote counts through Flask POST requests.
- Displays total coffee varieties and total votes.
- Responsive coffee-themed interface.

## Requirements

Python 3.10 or newer.

## Installation

Run:

pip install -r requirements.txt

## Start the application

python app.py

Open http://127.0.0.1:5000 in your browser.

## API Endpoints

GET /api/coffees - Returns all coffee items and vote counts.

POST /api/coffees/1/vote - Adds one vote to coffee item 1.

GET /api/health - Checks application status.

## Database

SQLite automatically creates coffee.db and initializes the coffee table and sample coffee items.

## Technologies

Python, Flask, SQLite, HTML5, CSS3, JavaScript and JSON.
