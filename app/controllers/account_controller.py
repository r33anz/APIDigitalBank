from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services.account_service import AccountService

account_bp = Blueprint("accounts", __name__)

@account_bp.get("/")
@jwt_required()
def list_my_accounts():
    # 1. Extraemos el ID del token (no de la URL)
    token_user_id = int(get_jwt_identity())
    
    # 2. Pasamos el ID del token al servicio
    accounts = AccountService.get_user_accounts(token_user_id=token_user_id)
    return jsonify([a.to_dict() for a in accounts]), 200


@account_bp.post("/")
@jwt_required()
def create_my_account():
    token_user_id = int(get_jwt_identity())
    account = AccountService.create_account(token_user_id=token_user_id)
    return jsonify(account.to_dict()), 201


@account_bp.get("/<int:account_id>")
@jwt_required()
def get_my_account(account_id: int):
    # 1. Extraemos el ID del token (quién eres)
    token_user_id = int(get_jwt_identity())
    
    # 2. El account_id viene de la URL (qué quieres ver)
    try:
        account = AccountService.get_account_for_user(
            target_account_id=account_id, 
            token_user_id=token_user_id
        )
    except LookupError as e:
        return jsonify({"error": str(e)}), 404
        
    return jsonify(account.to_dict()), 200