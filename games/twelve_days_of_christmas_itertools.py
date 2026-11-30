#!/usr/bin/env python3
from itertools import accumulate


def combine_gifts(old, new):
    return f"{new}\n  {old}"


days = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelveth"]
gifts_list = [
    "A partridge in a pear tree",
    "Two turtle doves, and",
    "Three French hens",
    "Four calling birds",
    "Five golden rings",
    "Six geese a-laying",
    "Seven swans a-swimming",
    "Eight maids a-milking",
    "Nine ladies dancing",
    "Ten lords a-leaping",
    "Eleven pipers piping",
    "Twelve drummers drumming",
]

for day, gifts in zip(days, accumulate(gifts_list, combine_gifts)):
    print(f"On the {day} day of Christmas, my true love sent to me\n  {gifts}\n")
