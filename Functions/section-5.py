def power(base,exponent=2):
    return base^exponent
print(power(3,))
def connect(host,port=3306,protocol='TCP'):
    return f'host:{host},\nport:{port},\nprotocol:{protocol}'
print(connect('sumanth'))
def discount_price(price,discount=10):
    return (price/100)*10
print(discount_price(1000))


'''
def func(name="Guest",age):
    parameter without a default follows parameter with a default
'''