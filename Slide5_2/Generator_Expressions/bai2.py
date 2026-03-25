gen_next = (x for x in range(16) if x % 3 == 0)
first = next(gen_next)  
second = next(gen_next) 
print(f"Giá trị đầu: {first}, Giá trị thứ hai: {second}")