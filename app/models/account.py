from ..extensions import db
from .base import TimestampMixin
import uuid


class Account(TimestampMixin, db.Model):
    __tablename__ = "accounts"

    id = db.Column(db.Integer, primary_key=True)
    # Número de cuenta único (ej. "ES123456789")
    account_number = db.Column(db.String(20), unique=True, nullable=False, index=True)
    # FK que apunta al User. index=True para acelerar búsquedas por dueño.
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    # SALDO EN CÉNTIMOS. Nunca float.
    balance_cents = db.Column(db.Integer, nullable=False, default=0)
    currency = db.Column(db.String(3), nullable=False, default="EUR")
    is_active = db.Column(db.Boolean, default=True, nullable=False)

    # Relación ORM: permite hacer user.accounts para obtener todas sus cuentas
    owner = db.relationship("User", backref="accounts")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "account_number": self.account_number,
            "balance_cents": self.balance_cents,
            "currency": self.currency,
            "is_active": self.is_active,
            "owner_id": self.owner_id,
        }
    
    @staticmethod
    def generate_account_number() -> str:
        # Genera algo como ES + 18 dígitos
        return "ES" + str(uuid.uuid4().int)[:18]

    def __repr__(self):
        return f"<Account {self.account_number} - {self.balance_cents} cents>"