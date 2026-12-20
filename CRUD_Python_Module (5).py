"""CRUD_Python_Module.py

Reusable CRUD module for the Austin Animal Center (AAC) outcomes data.
It connects to the animals collection in the aac database and provides
Create, Read, Update, and Delete methods that other Python scripts can
import and use.
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the animals collection in the aac database."""

    def __init__(self, username, password, host="localhost", port=27017,
                 db_name="aac", col_name="animals"):
        """Connect to MongoDB using the given user account.

        The aacuser account was created in the admin database, so
        authSource is set to "admin" even though the user only has a
        role in the aac database.
        """
        try:
            self.client = MongoClient(
                host=host,
                port=port,
                username=username,
                password=password,
                authSource="admin",
                serverSelectionTimeoutMS=5000,
            )
            # Send a ping so a bad username or password fails right away
            # instead of on the first insert or find.
            self.client.admin.command("ping")
            self.database = self.client[db_name]
            self.collection = self.database[col_name]
        except PyMongoError as error:
            print("Could not connect to MongoDB:", error)
            raise

    def create(self, data):
        """Insert one document into the collection.

        data: a dictionary of key/value pairs.
        Returns True if the insert succeeded, otherwise False.
        """
        # Reject anything that is not a non-empty dictionary
        if not isinstance(data, dict) or not data:
            print("Create failed: data must be a non-empty dictionary.")
            return False

        try:
            result = self.collection.insert_one(data)
            return bool(result.acknowledged)
        except PyMongoError as error:
            print("Create failed:", error)
            return False

    def read(self, query=None):
        """Find documents that match a query.

        query: a dictionary of key/value pairs to look up.
               An empty query or None returns every document.
        Returns a list of the matching documents. The list is empty if
        nothing matches or if the query fails.
        """
        if query is None:
            query = {}

        # Reject a query that is not a dictionary
        if not isinstance(query, dict):
            print("Read failed: query must be a dictionary.")
            return []

        try:
            # find() returns a cursor, so convert it to a list
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print("Read failed:", error)
            return []

    def update(self, query, new_values):
        """Change every document that matches a query.

        query: a non-empty dictionary of key/value pairs to look up.
        new_values: a dictionary of the key/value pairs to change. Plain
                    pairs are wrapped in $set. A dictionary that already
                    uses update operators (keys starting with $) is used
                    as it is.
        Returns the number of documents modified (0 if nothing changed
        or the update failed).
        """
        # An empty query would match every document, so require a real one
        if not isinstance(query, dict) or not query:
            print("Update failed: query must be a non-empty dictionary.")
            return 0
        if not isinstance(new_values, dict) or not new_values:
            print("Update failed: new values must be a non-empty dictionary.")
            return 0

        # Wrap plain key/value pairs in $set
        if not any(str(key).startswith("$") for key in new_values):
            new_values = {"$set": new_values}

        try:
            result = self.collection.update_many(query, new_values)
            return result.modified_count
        except PyMongoError as error:
            print("Update failed:", error)
            return 0

    def delete(self, query):
        """Remove every document that matches a query.

        query: a non-empty dictionary of key/value pairs to look up.
        Returns the number of documents removed (0 if nothing matched
        or the delete failed).
        """
        # An empty query would delete the whole collection, so refuse it
        if not isinstance(query, dict) or not query:
            print("Delete failed: query must be a non-empty dictionary.")
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print("Delete failed:", error)
            return 0
