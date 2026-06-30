
from ctypes import *

class TC_102(Structure):
    _fields_ = [
        ("command_id", c_uint32),
        ("DeltaVx", c_float),
        ("DeltaVy", c_float),
        ("DeltaVz", c_float)
    ]

tc = TC_102(7, 8.9, 7.7, 9.7)

print(f"Command ID: {tc.command_id}")
print(f"DeltaVx: {tc.DeltaVx}")
print(f"DeltaVy: {tc.DeltaVy}")
print(f"DeltaVz: {tc.DeltaVz}")