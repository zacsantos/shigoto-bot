from dateutil.relativedelta import relativedelta
import dotenv
import os
import io
import random
import re
import spacy
import string
import asyncio
import unicodedata
import warnings
from json import load, dumps, dump
from logs import log
from pymongo import MongoClient

nlp = spacy.load("pt_core_news_sm")

dotenv.load_dotenv();dbpass=os.getenv("dbpass")
cluster = MongoClient(f"mongodb+srv://bppbot:{dbpass}@cluster0.wqcjs.mongodb.net/Beppo?retryWrites=true&w=majority")
db = cluster["Beppo"]