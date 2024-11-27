class AccountsRegistry:
    registry = []

    @classmethod
    def add_account(cls, personal_account):
        cls.registry.append(personal_account)

    @classmethod
    def search_by_pesel(cls, pesel):
        for acc in cls.registry:
            if acc.pesel == pesel:
                return acc
        print("No account with given pesel number")
        return None

    @classmethod
    def accounts_count(cls):
        return len(cls.registry)

    @classmethod
    def delete_account(cls, pesel):
        account = cls.search_by_pesel(pesel)
        if account is not None:
            cls.registry.remove(account)
            return True
        return False