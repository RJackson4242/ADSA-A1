def deleteLeadingZeros(digits):
    i = 0
    while i < len(digits) - 1 and digits[i] == 0:
        i += 1
    return digits[i:]

def add(a, b, B):
    n = max(len(a), len(b))
    a = [0] * (n - len(a)) + a
    b = [0] * (n - len(b)) + b
    sum = []
    carry = 0
    for i in range(n - 1, -1, -1):
        total = a[i] + b[i] + carry
        sum.append(total % B)
        carry = total // B
    if carry:
        sum.append(carry)
    sum.reverse()
    return deleteLeadingZeros(sum)

def sub(a, b, B):
    n = len(a)
    b = [0] * (n - len(b)) + b
    res = []
    carry = 0
    for i in range(n - 1, -1, -1):
        diff = a[i] - b[i] - carry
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
        raise ZeroDivisionError
        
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
        for i in range(B - 1, -1, -1):
            prod = karatsuba(b, [i], B)
            
            prod = deleteLeadingZeros(prod)
            R = deleteLeadingZeros(R)
            if len(prod) < len(R) or (len(prod) == len(R) and prod <= R):
                q = i
                break
                
        Q.append(q)
        prod = karatsuba(b, [q], B)
        R = sub(R, prod, B)
        
    return deleteLeadingZeros(Q), deleteLeadingZeros(R)

def main():
    I1_str, I2_str, B_str = input().split()

    B = int(B_str)
    I1 = [int(c) for c in I1_str]
    I2 = [int(c) for c in I2_str]
    
    sum = "".join(str(i) for i in add(I1, I2, B))
    prod = "".join(str(i) for i in karatsuba(I1, I2, B))
    div = "".join(str(d) for d in divide(I1, I2, B))
    
    print(f"{sum} {prod} {div}")

if __name__ == "__main__":
    main()
