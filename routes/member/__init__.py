from flask import Blueprint

member_bp = Blueprint(
    "member",
    __name__
)

from .list import *
from .add import *
from .edit import *
from .delete import *
from .detail import *