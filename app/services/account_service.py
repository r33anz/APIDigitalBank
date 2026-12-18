from ..extensions import db
from ..models.account import Account


class AccountService:

    @staticmethod
    def create_account(token_user_id: int, currency: str = "EUR") -> Account:
        """Crea una cuenta para el usuario autenticado (token_user_id)."""
        account = Account(
            owner_id=token_user_id,
            account_number=Account.generate_account_number(),
            balance_cents=0,
            currency=currency,
        )
        db.session.add(account)
        db.session.commit()
        return account

    @staticmethod
    def get_user_accounts(token_user_id: int):
        """Devuelve SOLO las cuentas del usuario autenticado."""
        # Filtramos por owner_id (la columna) usando el token_user_id
        return Account.query.filter_by(owner_id=token_user_id, is_active=True).all()

    @staticmethod
    def get_account_for_user(target_account_id: int, token_user_id: int) -> Account:
        """
        Devuelve la cuenta SOLO si el owner_id de la BD coincide con el token_user_id.
        - target_account_id: Viene de la URL (ej. /api/accounts/1)
        - token_user_id: Viene del JWT (el usuario logueado)
        """
        # La consulta hace el filtro doble por seguridad
        account = Account.query.filter_by(
            id=target_account_id, 
            owner_id=token_user_id
        ).first()
        
        if not account:
            # No revelamos si la cuenta existe o no (seguridad)
            raise LookupError("Cuenta no encontrada")
        return account

    @staticmethod
    def get_all_accounts_for_admin():
        return Account.query.all()