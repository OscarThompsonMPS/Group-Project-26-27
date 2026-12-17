#! /usr/bin/env python3
""" Module to add a RFID tag and username identity """

import json
# inport json libary


# if there is no json run this to make one
def make_skeleton(rfid):
    """ return an empty JSON identity entry """
    return {
           rfid: None
           }


# add a user to identities json
def add_data():
    """ Add RFID tag and username """
    # ask for user infomation (scanning the card also works when adding the ID)
    rfid = input("please enter the ID number: ")
    name = input("please enter the name: ")

    try:
        # open in read
        with open("identities.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        # print(f"add_data {e}") # somthing has gone wrong
        data = make_skeleton(rfid)

    data[rfid] = name

    try:
        # now open in write mode to add the new user
        with open("identities.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)  # makes it easy to read
    except Exception as e:
        print(f"add_data {e}")  # somthing has gone wrong
        raise e


# if running the program diriectly does this
if __name__ == "__main__":
    print(__file__)
    print(__doc__)
    print("")
    add_data()
