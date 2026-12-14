from numbers import Real

class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        if not self._valid_amount(balance, allow_zero=True):
            raise ValueError("初始余额必须为非负数字")
        self.__balance = float(balance)

    @staticmethod
    def _valid_amount(amount, allow_zero=False):
        if isinstance(amount, bool) or not isinstance(amount, Real):
            return False
        return amount >= 0 if allow_zero else amount > 0

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if not self._valid_amount(amount):
            print(f"[{self.owner}] 存款失败：金额 {amount!r} 非法，必须为正数")
            return False
        self.__balance += amount
        print(f"[{self.owner}] 存款 {amount:.2f} 成功")
        return True

    def withdraw(self, amount):
        if not self._valid_amount(amount):
            print(f"[{self.owner}] 取款失败：金额 {amount!r} 非法，必须为正数")
            return False
        if amount > self.__balance:
            print(f"[{self.owner}] 取款失败：余额不足（余额 {self.__balance:.2f}，需 {amount:.2f}）")
            return False
        self.__balance -= amount
        print(f"[{self.owner}] 取款 {amount:.2f} 成功")
        return True

    def transfer(self, target, amount):
        if not isinstance(target, BankAccount):
            print(f"[{self.owner}] 转账失败：target 不是 BankAccount 对象")
            return False
        if target is self:
            print(f"[{self.owner}] 转账失败：不能转给自己")
            return False
        if not self._valid_amount(amount):
            print(f"[{self.owner}] 转账失败：金额 {amount!r} 非法，必须为正数")
            return False
        if amount > self.__balance:
            print(f"[{self.owner}] 转账失败：余额不足（余额 {self.__balance:.2f}，需 {amount:.2f}）")
            return False
        self.__balance -= amount
        target.__balance += amount
        print(f"[{self.owner}] 向 [{target.owner}] 转账 {amount:.2f} 成功")
        return True

    def __str__(self):
        return f"BankAccount(owner={self.owner!r}, balance={self.__balance:.2f})"

def show(step, a, b):
    print(f">>第 {step} 步余额 | {a.owner}: {a.get_balance():.2f} | {b.owner}: {b.get_balance():.2f}\n")

if __name__ == "__main__":
    a = BankAccount("张三", 100)
    b = BankAccount("李四", 50)
    print("初始状态:", a, "|", b, "\n")
    show(0, a, b)

    print("1) 存款：张三存 200，李四存 30")
    a.deposit(200)
    b.deposit(30)
    show(1, a, b)

    print("2) 取款：张三取 80")
    a.withdraw(80)
    show(2, a, b)

    print("3) 转账：张三转给李四 120")
    a.transfer(b, 120)
    show(3, a, b)

    print("4) 余额不足：张三取 500")
    a.withdraw(500)
    show(4, a, b)

    print("5) 余额不足：张三转给李四 1000")
    a.transfer(b, 1000)
    show(5, a, b)

    print("6) 非法金额：负数 / 0 / 字符串 / 布尔")
    a.deposit(-10)
    a.withdraw(0)
    b.deposit("100")
    a.transfer(b, True)
    show(6, a, b)

    print("7) 非法目标与自转账")
    a.transfer("不是账户", 10)
    a.transfer(a, 10)
    show(7, a, b)

    print("8) 封装验证：外部直接读 __balance")
    try:
        print(a.__balance)
    except AttributeError as e:
        print("  AttributeError:", e)
    print("  通过 get_balance() 读取:", a.get_balance())