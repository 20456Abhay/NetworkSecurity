import os
import sys
import certifi
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi

from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging

load_dotenv()
MONGO_DB_URL = os.getenv("MONGO_DB_URL")


def test_connection():
    client = None
    try:
        logging.info("Connecting to MongoDB Atlas")
        client = MongoClient(
            MONGO_DB_URL,
            server_api=ServerApi("1"),
            tlsCAFile=certifi.where(),
        )
        client.admin.command("ping")
        logging.info("MongoDB connection successful")
        print("Connected successfully")
    except Exception as e:
        raise NetworkSecurityException(e, sys)
    finally:
        if client:
            client.close()


if __name__ == "__main__":
    test_connection()