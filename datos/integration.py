import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from integracion.Souls.main import scrap
from main_db import priceCom

juego = scrap('dark souls 3')

priceCom(juego)
