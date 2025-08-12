# Matcha Setup Guide

This project is a minimal demonstration of the 42 Matcha subject using Python.
It provides registration, login and email verification features.

## Requirements

* Python 3.11 or later
* A Mailtrap account for testing emails

## Configuration

Set the following environment variables with your Mailtrap credentials:

```
export MAILTRAP_USER="your_user"
export MAILTRAP_PASS="your_pass"
```

You can optionally configure the server host and port:

```
export HOST="127.0.0.1"
export PORT="8000"
```

## Running the server

```
python -m app.server
```

Visit `http://localhost:8000` in your browser. Register a new user and check
Mailtrap inbox for the verification link.

The project stores its SQLite database in `data/app.db`.
