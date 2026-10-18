"""
RECORD CHECK  -  my version
===========================

Name  :  Syed Rayan Ali
Lane  :  IT      
Date  :  18 Oct 2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""


def check_record(value, limit):
    """Work out the difference, percent and status for one server."""
    difference = value - limit
    percent = (value / limit) * 100
    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"
    return difference, percent, status


def print_report(label, difference, percent, status):
    """Print one line of the report for a server."""
    print(f"{label}: {difference} GB, {percent:.1f}%, {status}")

records = [
    {"label": "srv-01", "value": 87, "limit": 120},
    {"label": "srv-02", "value": 125, "limit": 120},
    {"label": "srv-03", "value": 110, "limit": 120},
]

for record in records:
    difference, percent, status = check_record(record["value"], record["limit"])
    print_report(record["label"], difference, percent, status)




# ==========================================================================
# 4. Before you finish:
#
#    [ ] Run it and check every record's numbers are correct by hand
#    [ ] If you are loading from a file, check what happens when the file
#        does not exist - write the error down
#    [ ] Check every function still does one job
