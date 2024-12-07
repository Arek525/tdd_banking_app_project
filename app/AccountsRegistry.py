class AccountRegistry:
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