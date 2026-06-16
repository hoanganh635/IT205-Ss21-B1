"""
MoMo Wallet Simulation

Author: Student
"""

import logging
import re


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when transaction amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when wallet balance is insufficient."""


class Wallet:
    """Represent a MoMo wallet."""

    HIGH_VALUE_TRANSACTION = 10_000_000

    def __init__(self):
        """Initialize wallet with zero balance."""
        self.balance = 0

    def deposit(self, amount):
        """
        Deposit money into wallet.

        Args:
            amount (int): Deposit amount.

        Raises:
            InvalidAmountError
        """
        if amount <= 0:
            logging.error(
                "InvalidAmountError: Attempted to process %s VND.",
                amount
            )
            raise InvalidAmountError(
                "Số tiền giao dịch phải lớn hơn 0."
            )

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        """
        Transfer money.

        Args:
            phone (str): Receiver phone number.
            amount (int): Transfer amount.

        Raises:
            InvalidAmountError
            InsufficientBalanceError
        """
        if amount <= 0:
            logging.error(
                "InvalidAmountError: Attempted to process %s VND.",
                amount
            )
            raise InvalidAmountError(
                "Số tiền giao dịch phải lớn hơn 0."
            )

        if amount > self.balance:
            logging.error(
                "InsufficientBalanceError: Attempted to transfer "
                "%s VND with balance %s VND.",
                amount,
                self.balance
            )
            raise InsufficientBalanceError(
                "Số dư của bạn không đủ."
            )

        if amount >= self.HIGH_VALUE_TRANSACTION:
            logging.warning(
                "High value transaction detected: %s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
        """
        Return current balance.
        """
        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )
        return self.balance


def format_currency(amount):
    """
    Format currency with commas.
    """
    return f"{amount:,}"


def validate_phone(phone):
    """
    Validate Vietnamese phone number.
    """
    return bool(re.fullmatch(r"\d{10}", phone))


def display_menu():
    """
    Display CLI menu.
    """
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("====================================")


def handle_deposit(wallet):
    """
    Handle deposit operation.
    """
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{format_currency(amount)} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{format_currency(wallet.balance)} VND"
            )

            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )

        except InvalidAmountError as error:
            print(f"Lỗi: {error}")
            break


def handle_transfer(wallet):
    """
    Handle transfer operation.
    """
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not validate_phone(phone):
        print(
            "Lỗi: Số điện thoại phải gồm đúng 10 chữ số."
        )
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{format_currency(amount)} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{format_currency(wallet.balance)} VND"
        )

    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        logging.error(
            "ValueError: Invalid numeric input for transfer."
        )

    except InvalidAmountError as error:
        print(f"Lỗi: {error}")

    except InsufficientBalanceError as error:
        print(
            f"Giao dịch thất bại: {error}"
        )
        print(
            f"Số dư hiện tại: "
            f"{format_currency(wallet.balance)} VND"
        )


def handle_balance(wallet):
    """
    Display current balance.
    """
    balance = wallet.get_balance()

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{format_currency(balance)} VND"
    )


def main():
    """
    Main application.
    """
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        if choice == "1":
            handle_deposit(wallet)

        elif choice == "2":
            handle_transfer(wallet)

        elif choice == "3":
            handle_balance(wallet)

        elif choice == "4":
            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )

            logging.info("System shutdown")

            break

        else:
            print(
                "Vui lòng chọn từ 1 đến 4."
            )


if __name__ == "__main__":
    main()