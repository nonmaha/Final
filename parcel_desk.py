"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.

from parcel import Parcel

class ParcelDesk:
    def __init__(self):
        self._desk = {}
        self._owners = {}
        self._num_count = 1
        self._history = []
    
    def register(self, id, owner):
        if id in self._desk:
            raise ValueError("id already used.")
        p = Parcel(id, owner)
        self._desk[id] = p
        if owner in self._owners:
            self._owners[owner].append(id)
        else:
            self._owners[owner] = [id]
    
    def find(self, id):
        try:
            return self._desk[id]
        except KeyError:
            return "Not found"
    
    def pending_for(self, owner):
        temp = set()
        for id in self._owners[owner]:
            if self._desk[id]._collected == False:
                temp.add(id)
        return temp
    
    def pickup(self, id, owner):
        if id not in self._desk:
            raise KeyError("Not found id")
        if id not in self._owners[owner]:
            raise ValueError("wrong owner")
        if self._desk[id]._collected == True:
            raise ValueError("already collectd")
        
        self._desk[id].mark_collected()
        receipt = f"Receipt #{self._num_count}: {self._desk[id]._tracking_id} ({self._desk[id]._owner})"
        self._history.append(receipt)
        return receipt
    
    def history(self):
        return self._history
    
    def __len__(self):
        count = 0
        for k, v in self._desk.items:
            if v._collected == False:
                count += 1
        return count
    
    
# p = ParcelDesk()
# p.register("11", "Non")

# p.register("12", "Non")
# print(p.find("11"))
# print(p.find("12"))
# print(p._owners)
# print(p.pending_for("Non"))
# print(p.pickup("11", "Non"))
# print(p.pending_for("Non"))
