def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1, modulus)
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value

def rabin_karp_search(text, pattern):
    substring_length = len(pattern)
    main_string_length = len(text)
    base = 256
    modulus = 101

    pattern_hash = polynomial_hash(pattern, base, modulus)
    current_hash = polynomial_hash(text[:substring_length], base, modulus)
    h_multiplier = pow(base, substring_length - 1, modulus)

    for i in range(main_string_length - substring_length + 1):
        if pattern_hash == current_hash:
            if text[i:i+substring_length] == pattern:
                return i
        if i < main_string_length - substring_length:
            current_hash = (current_hash - ord(text[i]) * h_multiplier) % modulus
            current_hash = (current_hash * base + ord(text[i + substring_length])) % modulus
            if current_hash < 0:
                current_hash += modulus
    return -1