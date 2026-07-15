from exa_py import Exa
import os

def exa():
    return Exa(api_key=os.environ['EXA_API_KEY'])
