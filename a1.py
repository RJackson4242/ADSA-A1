def deleteLeadingZeros(digits):
    idx = 0
    while idx < len(digits) - 1 and digits[idx] == 0:
        idx += 1
    return digits[idx:]

def add(a, b, B):
    n = max(len(a), len(b))
    a_padded = [0] * (n - len(a)) + a
    b_padded = [0] * (n - len(b)) + b
    res = []
    carry = 0
    for i in range(n - 1, -1, -1):
        total = a_padded[i] + b_padded[i] + carry
        res.append(total % B)
        carry = total // B
    if carry:
        res.append(carry)
    res.reverse()
    return deleteLeadingZeros(res)

def sub(a, b, B):
    n = len(a)
    b_padded = [0] * (n - len(b)) + b
    res = []
    carry = 0
    for i in range(n - 1, -1, -1):
        diff = a[i] - b_padded[i] - carry
        if diff < 0:
            diff += B
            carry = 1
        else:
            carry = 0
        res.append(diff)
    
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    res.reverse()
    return res

def karatsuba(a, b, B):
    a = deleteLeadingZeros(a)
    b = deleteLeadingZeros(b)
    n = max(len(a), len(b))

    if n == 1:
        prod = a[0] * b[0]
        return [prod // B, prod % B] if prod >= B else [prod]
    
    a_padded = [0] * (n - len(a)) + a
    b_padded = [0] * (n - len(b)) + b
    
    k = n // 2
    a1 = a_padded[:n - k]
    a0 = a_padded[n - k:]
    b1 = b_padded[:n - k]
    b0 = b_padded[n - k:]
    
    p2 = karatsuba(a1, b1, B)
    p0 = karatsuba(a0, b0, B)
    
    sum_a = add(a1, a0, B)
    sum_b = add(b1, b0, B)
    p_mid = karatsuba(sum_a, sum_b, B)
    
    p1 = sub(p_mid, add(p2, p0, B), B)
    
    term2 = p2 + [0] * (2 * k) if p2 != [0] else [0]
    term1 = p1 + [0] * k if p1 != [0] else [0]
    
    return add(term2, add(term1, p0, B), B)

def divide(a, b, B):
    a = deleteLeadingZeros(a)
    b = deleteLeadingZeros(b)
    
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError("division by zero")
        
    if len(a) < len(b) or (len(a) == len(b) and a < b):
        return [0], a
    
    Q = []
    R = [0]
    
    for d in a:
        if len(R) == 1 and R[0] == 0:
            R = [d]
        else:
            R = R + [d]
            
        q = 0
        for candidate in range(B - 1, -1, -1):
            prod = karatsuba(b, [candidate], B)
            
            prod_clean = deleteLeadingZeros(prod)
            R_clean = deleteLeadingZeros(R)
            if len(prod_clean) < len(R_clean) or (len(prod_clean) == len(R_clean) and prod_clean <= R_clean):
                q = candidate
                break
                
        Q.append(q)
        prod = karatsuba(b, [q], B)
        R = sub(R, prod, B)
        
    return deleteLeadingZeros(Q), deleteLeadingZeros(R)

def main():
    I1_str, I2_str, B_str = input().split()
    B = int(B_str)
    
    I1= [int(c) for c in I1_str]
    I2 = [int(c) for c in I2_str]
    
    sum_digits = add(I1, I2, B)
    sum_str = "".join(str(d) for d in sum_digits)
    
    prod_digits = karatsuba(I1, I2, B)
    prod_str = "".join(str(d) for d in prod_digits)

    q_digits, _ = divide(I1, I2, B)
    q_str = "".join(str(d) for d in q_digits)
    
    print(f"{sum_str} {prod_str} {q_str}")

if __name__ == "__main__":
    main()
