while True:
    text = input('Enter the amount: ')
    try:
        amount = float(text)
        break
    except ValueError:
        print('That is not a number, try again')

print('Amount: ', amount)