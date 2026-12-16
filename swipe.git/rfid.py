#! /usr/bin/env python3

"""
Module to scan a RFID tag and allow or deny access
8/12/2026
contibutors:
Jamie
Leo
"""

from datetime import datetime
import json
from time import sleep


# if there is no json make one
def make_skeleton(date_time):
    """ Return an empty JSON log entry """
    return {
           date_time: {"date": None, "time": None,
                       "rfid": None, "name": None, },
           }


# open identities.json in read mode to load them all
def load_identities():
    """ Load and then return all known identities """
    try:
        with open("identities.json", "r", encoding="utf-8") as f:
            identities = json.load(f)
    except Exception as e:
        print(f"load_identities {e}")
        raise e
    return identities


# asks for the ID card to be scanned
def scan_card():
    """ Read scanner returning the card Id read """
    identity = input("Please Scan ID Card: ")
    return identity


# searches the identities.json for the scanned ID
def search_identities(identities, card_id):
    """ Search the identities list for the card_id """
    try:
        for identity, name in identities.items():
            if identity == card_id:
                print(f"Found {identity} {name}")
                return name
    except Exception as e:
        print(f"search_identities {e}")
        raise e
    return None


# log down date, time, ID and name
def log_data(card_id, name):
    """ Log what happened and then inform the operator """

    # Get the current date and time
    date = datetime.now().strftime("%d/%m/%Y")
    time = datetime.now().strftime("%H:%M:%S")
    date_time = date + " " + time

    try:
        with open("log.json", "r", encoding="utf-8") as f:
            log = json.load(f)
    except Exception as e:
        # print(f"log_data {e}")
        # Rather than 'raise e' create a skeleton entry
        log = make_skeleton(date_time)

    # if the card id was not found then name will be 'null'
    log[date_time] = {"date": date, "time": time,
                      "rfid": card_id, "name": name, }

    try:
        with open("log.json", "w", encoding="utf-8") as f:
            json.dump(log, f, indent=4)  # makes it easy to read
    except Exception as e:
        print(f"log_data {e}")
        raise e

    # print the results of the scan
    print(f"Date: {date} at time: {time}")
    print(f"Card scanned: {card_id}")
    if name is not None:
        print(f"User: {name}")
        print("Access Approved")
    else:
        print("User: Unknown")
        print("Access Declined")
    # ensures 2 card cannot be swipped in the same second to prevent exploit 
    sleep(1)


# do this if the program is being run directly
if __name__ == "__main__":
    print(__file__)
    print(__doc__)
    print("")
    identities = load_identities()
    try:
        while True:
            card_id = scan_card()
            name = search_identities(identities, card_id)
            log_data(card_id, name)
    except KeyboardInterrupt:
        print("")
    except Exception as e:
        print(f"main {e}")
        raise e
