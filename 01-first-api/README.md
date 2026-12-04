# First API Integration

## Overview

This project demonstrates how to retrieve user information from an external REST API using Python and the Requests library.

It introduces HTTP GET requests, JSON response processing, and exception handling.

## Business Scenario

A Python application requests customer information from an external API and retrieves relevant details for further processing.

## Learning Objectives

- Understand HTTP GET requests.
- Connect to an external REST API.
- Handle HTTP responses.
- Parse JSON data.
- Extract information from Python dictionaries.
- Implement exception handling.
- Configure request timeouts.

## API Endpoint

`https://jsonplaceholder.typicode.com/users/1`

**HTTP Method:** GET

## Technologies

- Python
- Requests
- REST API
- JSON

## How to Run

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Execute the script:

   ```bash
   python api_integration.py
   ```

## Expected Output

The application retrieves and displays:

- Customer name.
- Customer email.

## Error Handling

The application handles:

- Request timeouts.
- HTTP errors.
- Invalid JSON responses.

## Notes

JSONPlaceholder is a testing API that provides sample user information.