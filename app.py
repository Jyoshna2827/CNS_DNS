from flask import Flask, render_template, request, jsonify
import pyDes
import binascii

app = Flask(__name__)

def get_des_algorithm_steps(plaintext, key):
    """Generate detailed DES algorithm steps for ENCRYPTION"""
    
    # Convert inputs to bytes
    plaintext_bytes = plaintext.encode()
    key_bytes = key.encode()
    
    # Add PKCS5 padding
    padding_length = 8 - (len(plaintext_bytes) % 8)
    padded_plaintext = plaintext_bytes + bytes([padding_length] * padding_length)
    
    steps = []
    
    # Step 1: Input
    steps.append({
        'step': 1,
        'title': 'Input Data',
        'description': 'Plaintext and Key received',
        'details': {
            'Plaintext': plaintext,
            'Plaintext (Hex)': binascii.hexlify(plaintext_bytes).decode(),
            'Secret Key': key,
            'Key (Hex)': binascii.hexlify(key_bytes).decode()
        }
    })
    
    # Step 2: Padding
    steps.append({
        'step': 2,
        'title': 'PKCS5 Padding',
        'description': f'Add {padding_length} bytes of padding',
        'details': {
            'Original Length': str(len(plaintext_bytes)),
            'Padding Bytes': str(padding_length),
            'Padded Length': str(len(padded_plaintext)),
            'Padded Plaintext (Hex)': binascii.hexlify(padded_plaintext).decode()
        }
    })
    
    # Step 3: Key Schedule
    steps.append({
        'step': 3,
        'title': 'Key Schedule Generation',
        'description': 'Generate 16 round keys from the original key',
        'details': {
            'Key Length': '8 bytes (64 bits)',
            'Round Keys': '16 keys of 48 bits each',
            'Process': 'Permutation, Splitting, Left/Right shift, Compression permutation'
        }
    })
    
    # Step 4: Initial Permutation
    steps.append({
        'step': 4,
        'title': 'Initial Permutation (IP)',
        'description': 'Rearrange 64-bit block according to IP table',
        'details': {
            'Input Block': binascii.hexlify(padded_plaintext[:8]).decode(),
            'Block Size': '64 bits',
            'Operation': 'Permute bits using standard DES IP table',
            'Output': 'Permuted 64-bit block'
        }
    })
    
    # Step 5: 16 Rounds of Feistel
    steps.append({
        'step': 5,
        'title': '16 Rounds of Feistel Network',
        'description': 'Process data through 16 encryption rounds',
        'details': {
            'Rounds': '16',
            'Each Round': 'Expansion, Key Mixing (XOR), S-Box Substitution, P-Box Permutation',
            'Process': 'Split 64-bit block into L(left-32 bits) and R(right-32 bits)',
            'Formula': 'L_new = R_old, R_new = L_old XOR f(R_old, RoundKey_i)'
        }
    })
    
    # Step 6: Final Permutation
    steps.append({
        'step': 6,
        'title': 'Final Permutation (IP^-1)',
        'description': 'Apply inverse of initial permutation',
        'details': {
            'Input': '64-bit block after 16 rounds',
            'Operation': 'Apply inverse permutation table',
            'Output': 'Encrypted 64-bit block (ciphertext)'
        }
    })
    
    # Step 7: Output
    des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
    ciphertext = des.encrypt(plaintext)
    
    steps.append({
        'step': 7,
        'title': 'Final Output',
        'description': 'Ciphertext generated',
        'details': {
            'Ciphertext (Hex)': binascii.hexlify(ciphertext).decode(),
            'Ciphertext (Bytes)': str(ciphertext),
            'Ciphertext Length': str(len(ciphertext)),
            'Encryption Mode': 'ECB (Electronic CodeBook)'
        }
    })
    
    return steps, ciphertext

def get_des_decryption_steps(ciphertext_hex, key):
    """Generate detailed DES algorithm steps for DECRYPTION"""
    
    # Convert inputs
    ciphertext = binascii.unhexlify(ciphertext_hex)
    key_bytes = key.encode()
    
    steps = []
    
    # Step 1: Input
    steps.append({
        'step': 1,
        'title': 'Input Ciphertext',
        'description': 'Ciphertext and Key received for decryption',
        'details': {
            'Ciphertext (Hex)': ciphertext_hex,
            'Ciphertext Length': str(len(ciphertext)),
            'Secret Key': key,
            'Key (Hex)': binascii.hexlify(key_bytes).decode()
        }
    })
    
    # Step 2: Key Schedule
    steps.append({
        'step': 2,
        'title': 'Key Schedule Generation',
        'description': 'Generate 16 round keys from the original key (same as encryption)',
        'details': {
            'Key Length': '8 bytes (64 bits)',
            'Round Keys': '16 keys of 48 bits each',
            'Process': 'Permutation, Splitting, Left/Right shift, Compression permutation',
            'Note': 'Keys are used in REVERSE order (K16, K15, ..., K1)'
        }
    })
    
    # Step 3: Initial Permutation
    steps.append({
        'step': 3,
        'title': 'Initial Permutation (IP)',
        'description': 'Rearrange 64-bit ciphertext block according to IP table',
        'details': {
            'Input Block': ciphertext_hex[:16],
            'Block Size': '64 bits',
            'Operation': 'Permute bits using standard DES IP table',
            'Output': 'Permuted 64-bit block'
        }
    })
    
    # Step 4: 16 Rounds of Feistel (Reverse)
    steps.append({
        'step': 4,
        'title': '16 Rounds of Feistel Network (Reverse)',
        'description': 'Process data through 16 decryption rounds using reversed keys',
        'details': {
            'Rounds': '16',
            'Key Order': 'K16, K15, K14, ..., K2, K1 (REVERSED)',
            'Each Round': 'Expansion, Key Mixing (XOR), S-Box Substitution, P-Box Permutation',
            'Process': 'Same structure as encryption but keys applied in reverse',
            'Formula': 'L_new = R_old, R_new = L_old XOR f(R_old, RoundKey_i)'
        }
    })
    
    # Step 5: Final Permutation
    steps.append({
        'step': 5,
        'title': 'Final Permutation (IP^-1)',
        'description': 'Apply inverse of initial permutation',
        'details': {
            'Input': '64-bit block after 16 rounds',
            'Operation': 'Apply inverse permutation table',
            'Output': 'Plaintext block (before padding removal)'
        }
    })
    
    # Step 6: Remove Padding
    des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
    decrypted_bytes = des.decrypt(ciphertext)
    decrypted_text = decrypted_bytes.decode()
    
    steps.append({
        'step': 6,
        'title': 'Remove PKCS5 Padding',
        'description': 'Remove padding bytes added during encryption',
        'details': {
            'Padded Plaintext (Hex)': binascii.hexlify(decrypted_bytes).decode(),
            'Padding Length': str(decrypted_bytes[-1]),
            'Original Plaintext': decrypted_text,
            'Original Plaintext (Hex)': binascii.hexlify(decrypted_text.encode()).decode()
        }
    })
    
    # Step 7: Final Output
    steps.append({
        'step': 7,
        'title': 'Final Output',
        'description': 'Original plaintext recovered',
        'details': {
            'Plaintext': decrypted_text,
            'Length': str(len(decrypted_text)),
            'Status': 'Decryption Complete ✓'
        }
    })
    
    return steps

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        plaintext = request.form['plaintext']
        key = request.form['key']
        
        if len(key) != 8:
            error = "Key must be exactly 8 bytes long"
            return render_template('index.html', error=error)
        
        encryption_steps, ciphertext = get_des_algorithm_steps(plaintext, key)
        decryption_steps = get_des_decryption_steps(binascii.hexlify(ciphertext).decode(), key)
        
        des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
        decrypted = des.decrypt(ciphertext).decode()
        
        return render_template('index.html', plaintext=plaintext, key=key, 
                             ciphertext=binascii.hexlify(ciphertext).decode(), 
                             decrypted=decrypted, 
                             encryption_steps=encryption_steps,
                             decryption_steps=decryption_steps)
    
    return render_template('index.html')

@app.route('/algorithm-info')
def algorithm_info():
    """Return detailed DES algorithm information"""
    info = {
        'title': 'DES Algorithm Overview',
        'description': 'Data Encryption Standard (DES) is a symmetric encryption algorithm',
        'block_size': '64 bits (8 bytes)',
        'key_size': '56 bits effective (64 bits with parity)',
        'rounds': '16',
        'operation': 'Feistel Network',
        'flowchart': {
            '1': 'Input: 64-bit plaintext, 56-bit key',
            '2': 'Apply PKCS5 Padding if needed',
            '3': 'Generate 16 round keys from master key',
            '4': 'Apply Initial Permutation (IP) to plaintext',
            '5': 'Split into left (L0) and right (R0) halves',
            '6-21': 'Perform 16 rounds: Li = R(i-1), Ri = L(i-1) XOR f(R(i-1), Ki)',
            '22': 'Combine final L16 and R16 (swap order to R16L16)',
            '23': 'Apply Final Permutation (IP^-1)',
            '24': 'Output: 64-bit ciphertext'
        }
    }
    return jsonify(info)

if __name__ == '__main__':
    app.run()