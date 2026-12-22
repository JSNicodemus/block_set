from flask import Blueprint

sets_bp = Blueprint("sets", __name__, url_prefix="/sets")

@sets_bp.get("/")
def list_sets():
    return "ok"