num = int(input("Enter a number: "))
original_num = num
sum_of_powers = 0
order = len(str(num))

for digit_char in str(num):
    digit = int(digit_char)
    sum_of_powers += digit ** order

if sum_of_powers == original_num:
    print(f"{original_num} is an Armstrong number.")
else:
    print(f"{original_num} is not an Armstrong number.")