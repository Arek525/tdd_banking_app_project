#python3 -m flask --app API.py run
from crypt import methods

from flask import Flask, request, jsonify
from .AccountsRegistry import AccountsRegistry
from .PersonalAccount import PersonalAccount
from .Account import Konto
app = Flask(__name__)

@app.route("/api/accounts", methods=['POST'])
def create_account():
    data = request.get_json()
    szukane = AccountsRegistry.search_by_pesel(data["pesel"])
    if szukane is not None:
        return jsonify({"error": "Pesel is already in database."}), 409

    print(f"Create account request: {data}")
    konto = PersonalAccount(data["imie"], data["nazwisko"], data["pesel"])
    AccountsRegistry.add_account(konto)
    return jsonify({"message": "Account created"}), 201


@app.route("/api/accounts/<pesel>", methods=['GET'])
def get_account_by_pesel(pesel):
    account = AccountsRegistry.search_by_pesel(pesel)
    if not account:
        return jsonify({"error": "Account not found"}), 404

    return jsonify({
        "imie": account.imie,
        "nazwisko": account.nazwisko,
        "pesel": account.pesel,
    }), 200


@app.route("/api/accounts/<pesel>", methods=['PATCH'])
def update_account(pesel):
    account = AccountsRegistry.search_by_pesel(pesel)
    if not account:
        return jsonify({"error": "Account not found"}), 404

    data = request.get_json()
    print(f"Update account request: {data}")
    if "imie" in data:
        account.imie = data["imie"]
    if "nazwisko" in data:
        account.nazwisko = data["nazwisko"]

    return jsonify({"message": "Account updated"}), 200


@app.route("/api/accounts/<pesel>", methods=['DELETE'])
def delete_account(pesel):
    if not AccountsRegistry.delete_account(pesel):
        return jsonify({"error": "Account not found"}), 404

    return jsonify({"message": "Account deleted"}), 200


@app.route("/api/accounts/count", methods=['GET'])
def get_accounts_count():
    count = AccountsRegistry.accounts_count()
    return jsonify({"count": count}), 200

@app.route("/api/accounts/<pesel>/transfer", methods=["POST"])
def transfers(pesel):
    account = AccountsRegistry.search_by_pesel(pesel)
    if account is None:
        return jsonify({"error": "Account not found"}), 404

    data = request.get_json()
    amount = data["amount"]
    transfer_type = data["type"]
    initial_balance = account.saldo

    if transfer_type == "incoming":
        account.przelew_przychodzacy(amount)
        return jsonify({"message": "You received an incoming transfer"}), 200

    elif transfer_type == "outgoing":
        account.przelew_wychodzacy(amount)
        if account.saldo == initial_balance - amount:
            return jsonify({"message": "The transfer was accepted for execution"}), 200
        else:
            return jsonify({"error": "The transaction failed"}), 422

    elif transfer_type == "express":
        account.przelew_wychodzacy_ekspresowy(amount)
        if account.saldo == initial_balance - amount - 1 or account.saldo == initial_balance - amount - 5:
            return jsonify({"message": "The transfer was accepted for execution"})
        else:
            return jsonify({"error": "The transaction failed"}), 422

    else:
        return jsonify({"error": "Wrong type of transfer"}), 400