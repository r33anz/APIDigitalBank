from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from ..services.account_service import AccountService
from ..utils.decorators import role_required

admin_bp = Blueprint("admin", __name__)


@admin_bp.get("/accounts")
@jwt_required()
@role_required("admin")
def list_all_accounts():
    accounts = AccountService.get_all_accounts_for_admin()
    return jsonify([a.to_dict() for a in accounts]), 200