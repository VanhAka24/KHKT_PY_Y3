def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime_gen = (x for x in range(1, 21) if is_prime(x))

print(next(prime_gen)) 
print(next(prime_gen))
print(next(prime_gen)) 
print(next(prime_gen)) 
