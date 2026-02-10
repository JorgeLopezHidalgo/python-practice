# x=5
# x+=3
# x-=3
# x*=2
# x/=2
# x%=2

# y=20

# y//=2 #Division Entera
# y**=3 #Exponente 10 * 10 * 10

# print(y)  # Output: 8

# #WALRUS (morsa) :=
# print(n := 10)  # Output: 10
# print(n)
from webbrowser import get


def get_number(amount, denomination):
    return int(denomination * amount)


print(get_number(5, 9))


def get_leftover_of_bills(amount, denomination):
    """

    :param amount: float - the total starting value.
    :param denomination: int - the value of a single bill.
    :return: float - the amount that is "leftover", given the current denomination.
    """
    return amount // denomination


print(get_leftover_of_bills(127.5, 5))


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """
    :param budget: float - the amount of your money you are planning to exchange.
    :param exchange_rate: float - the unit value of the foreign currency.
    :param spread: int - percentage that is taken as an exchange fee.
    :param denomination: int - the value of a single bill.
    :return: int - maximum value you can get.
    """

    spread_decimal = spread / 100
    rate_with_spread = exchange_rate * (1 + spread_decimal)  # te sale más caro
    foreign_amount = budget / rate_with_spread  # por eso divides

    return int((foreign_amount // denomination) * denomination)


print(exchangeable_value(127.25, 1.20, 10, 20))
