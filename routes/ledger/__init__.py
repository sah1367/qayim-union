from flask import Blueprint

ledger_bp = Blueprint("ledger", __name__)

from .list import *
from .add import *
from .detail import *
from .edit import *
from .delete import *
from .expenses import *
