# First Customer API

## Overview

This project demonstrates how to submit customer information to an external API using Python and the Requests library.

It simulates a customer submission workflow similar to an integration between a Python application and a CRM system.

## Business Scenario

A customer submits their information. The Python application sends that information to an external CRM API.

## Learning Objectives

- Create Python dictionaries containing customer information.
- Convert Python data into JSON requests.
- Send HTTP POST requests.
- Validate HTTP response status.
- Extract identifiers returned by an API.
- Handle request and response errors.

## API Endpoint

`https://jsonplaceholder.typicode.com/posts`

**HTTP Method:** POST

**Content-Type:** application/json

## Technologies

- Python
- Requests
- REST API
- JSON

## How to Run

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Execute the script:

   ```bash
   python api_integration.py
   ```

## Expected Behavior

The application submits customer information and displays:

- HTTP response status code.
- Created record ID.
- API response data.

**Note:** JSONPlaceholder is a testing API. POST requests simulate resource creation and do not permanently store customer records.