from app.database.database import SessionLocal
from app.services.wallet_service import WalletService
from app.models.user import User

db = SessionLocal()

try:
    wallet_service = WalletService(db)

    # Test kullanıcısının ID'sini buraya yaz
    user_id = 1

    print("İlk bakiye:", wallet_service.get_balance(user_id))

    # Para yatırma
    result = wallet_service.deposit(user_id, 100)
    print("Yatırma sonrası bakiye:", result)

    # Para çekme
    result = wallet_service.withdraw(user_id, 30)
    print("Çekme sonrası bakiye:", result)

    # İşlem geçmişi
    wallet = wallet_service.get_wallet(user_id)

    transactions = wallet_service.transaction_repository.get_by_wallet_id(
        wallet.wallet_id
    )

    print("\nİşlem geçmişi:")

    for transaction in transactions:
        print(
            transaction.transaction_type,
            transaction.amount
        )

finally:
    db.close()