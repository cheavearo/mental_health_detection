from src.mental_health_detection.logging.logger import logging
from src.mental_health_detection.exception.exception import MentalHealthException
import os
import sys

def test(a, b):
    try:
        c = a / b
        logging.info(f"division of {a} and {b} is starting!")
        return c
    except Exception as e:
        raise MentalHealthException(e, sys)

d = test(10,0)
print(d)


