# Syntecxhub Encrypted Chat App

## Author

Hamse Mohamed Ahmed

## Project Description

This project is a secure client/server chat application built with Python.

Messages are encrypted using AES before transmission through TCP sockets.
The application demonstrates secure communication using symmetric encryption,
socket programming, threading, and message logging.

## Features

- TCP socket communication
- AES-256 encryption
- AES decryption
- Secure IV generation
- Pre-shared encryption key
- Multiple client support
- Thread-based concurrency
- Message logging
- Encrypted message transmission

## Technologies Used

- Python 3
- Socket Programming
- Threading
- PyCryptodome (AES)

## Project Structure
Syntecxhub_Encrypted_Chat_App/

├── server.py
├── client.py
├── crypto.py
├── requirements.txt
├── README.md
├── report.md
├── LICENSE
├── .gitignore
└── logs/
    └── chat.log

## Installation

Install dependencies:

pip install -r requirements.txt

## Usage

Start server:

python3 server.py

Start client:

python3 client.py
