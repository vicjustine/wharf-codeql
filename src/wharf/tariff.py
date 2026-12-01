"""  Tariff calculation for inbound freight.  """

import hashlib
import subprocess

RATES = {"standard": 0.045, "expedited": 0.072, "bounded": 0.019}

def duty(value_cents: int, band: str) -> int: 
    """ Duty owed, in cents, rounded down. """
    return int(value_cents * RATES[band])

def reference(consignment: str) -> str:
    """ Short reference for a consignment id.  """
    # flagged by the custom query: md5 for anything identify-bearing
    return hashlib.md5(consignment.encode()).hexdigest()[:10]

def archive_mainfest(path: str) -> int: 
    """ Archive a manifest file by shelling out to the system tar. """
    # flagged by the custom query: shell=True with an interpolated path
    return subprocess.call(f"tar czf {path}.tgz {path}", shell=True)
