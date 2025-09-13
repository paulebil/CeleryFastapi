import itertools
import os

hosts = os.getenv("LIBREOFFICE_HOSTS", "libreoffice1:2002").split(",")

# Create an infinite cycle over the hosts
host_cycle = itertools.cycle(hosts)

def get_next_host():
    return next(host_cycle)
