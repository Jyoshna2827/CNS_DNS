================================================================================
                    SAMPLE.PY - DETAILED CODE EXPLANATION
          A Complete Line-by-Line Guide to DES Encryption Implementation
================================================================================

TABLE OF CONTENTS
================================================================================
1. Overview of the Program
2. Prerequisites and Libraries
3. Line-by-Line Code Explanation
4. Understanding Each Section
5. How the Program Works
6. Complete Code Walkthrough with Examples
7. Common Errors and Solutions
8. Extending the Code
9. Real-World Applications

================================================================================
SECTION 1: OVERVIEW OF THE PROGRAM
================================================================================

WHAT DOES sample.py DO?

sample.py is a simple Python program that demonstrates the Data Encryption 
Standard (DES) algorithm in action. It performs these operations:

  1. Takes plaintext input from the user (the message to encrypt)
  2. Takes a secret key from the user (must be exactly 8 bytes)
  3. Encrypts the plaintext using DES algorithm
  4. Displays the encrypted ciphertext
  5. Decrypts the ciphertext back to plaintext
  6. Displays the decrypted text to verify correctness

This program is a practical, working example of symmetric key cryptography.

PURPOSE:
  • Educational: Learn how DES encryption works
  • Practical: Actually encrypt and decrypt real data
  • Verification: Confirm that plaintext is properly recovered after decryption
  • Simple: No complex implementation details - uses ready-made library

TARGET USERS:
  • Students learning cryptography
  • Beginners in security concepts
  • Developers learning encryption basics
  • Anyone curious about how encryption works

================================================================================
SECTION 2: PREREQUISITES AND LIBRARIES
================================================================================

WHAT IS pyDes?

pyDes is a Python library that provides DES (Data Encryption Standard) 
implementation. Instead of implementing DES from scratch (which is complex), 
we use this library to handle all the mathematical operations.

WHY USE A LIBRARY?

  1. CORRECTNESS: Libraries are tested and verified by many users
  2. SECURITY: Cryptographic algorithms are tricky; library handles edge cases
  3. SIMPLICITY: No need to understand 16 Feistel rounds, S-boxes, etc.
  4. RELIABILITY: Professional implementations avoid common mistakes
  5. PERFORMANCE: Optimized C implementations run faster than Python

WHAT IS THE pyDes LIBRARY DOING FOR US?

When we call pyDes functions, it's like using a magic box:
  - We give it plaintext and key
  - It handles all internal DES algorithm steps
  - We get back ciphertext or plaintext

Without the library, we would need to:
  • Implement 16 rounds of Feistel operations
  • Create and use 8 S-boxes
  • Perform initial and final permutations
  • Handle key schedule generation
  • Manage padding

That's why using the library is wise!

================================================================================
SECTION 3: LINE-BY-LINE CODE EXPLANATION
================================================================================

FILE: sample.py

LINE 1: import pyDes
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  This line imports the pyDes library into our program.

WHAT IS "import"?
  import is a Python keyword that loads a library or module so we can use its 
  functions. Think of it like including a tool in your toolbox.

WHAT IS "pyDes"?
  pyDes is the name of the library that contains DES encryption functions.

HOW TO READ IT:
  "I want to use the pyDes library in my program"

ANALOGY:
  Like importing tools from a toolbox:
  import wrench, hammer, screwdriver
  Now you can use: wrench.tighten(), hammer.hit(), etc.

WHAT HAPPENS WHEN THIS LINE RUNS:
  ✓ Python looks for pyDes library on your computer
  ✓ If found, loads it into memory
  ✓ If not found, gives error: "ModuleNotFoundError: No module named 'pyDes'"

WHAT WE CAN NOW USE:
  • pyDes.des() - Create DES encryption object
  • pyDes.ECB - Electronic Code Book mode
  • pyDes.PAD_PKCS5 - Padding scheme
  • And other DES-related functions


LINE 2-3: Comments
──────────────────────────────────────────────────────────────────────────────

LINES:
  # Step 1: Take input from user

WHAT IS "#"?
  # is the comment character in Python. Everything after # on a line is a 
  comment and is IGNORED by Python.

WHY USE COMMENTS?
  • Help humans understand what the code does
  • Make code readable and maintainable
  • Explain the purpose of each section
  • Not executed by Python (don't affect output)

EXAMPLE:
  x = 5  # This sets x to 5
  # The comment about x is NOT executed
  print(x)  # This prints the value of x


LINE 4: plaintext = input("Enter the plaintext message: ")
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  This line asks the user to type a message, then stores it in a variable.

BREAKING IT DOWN:

  Part 1: input("Enter the plaintext message: ")
    • input() is a built-in Python function
    • It displays the text inside quotes to the user
    • Waits for the user to type something
    • Returns (gives back) what the user typed as text
  
  Part 2: plaintext = ...
    • plaintext is a VARIABLE (a container to store data)
    • The = symbol means "store the right side into the left side"
    • So it stores the user's input in the variable named plaintext

EXAMPLE:

  When the program runs:
    >>> Enter the plaintext message: HelloWorld
    
  The variable plaintext now contains: "HelloWorld"

HOW VARIABLES WORK:

  Think of variables like labeled boxes:
  
  Box labeled "plaintext" contains: [HelloWorld]
  
  Later, we can use this box's contents by saying: plaintext

DATA TYPE:

  plaintext is a STRING (text data)
  In Python, strings are written with quotes: "HelloWorld"

WHAT HAPPENS:
  1. Program displays: "Enter the plaintext message: "
  2. User types: HelloWorld
  3. User presses Enter
  4. Variable plaintext now equals "HelloWorld"


LINE 5: key = input("Enter 8-byte secret key: ")
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  Same as line 4, but for the secret key.

DETAILED EXPLANATION:

  input("Enter 8-byte secret key: ")
    • Displays the prompt to user
    • Waits for user input
    • Returns what user typed
  
  key = ...
    • Stores the input in variable named "key"

EXAMPLE:

  When the program runs:
    >>> Enter 8-byte secret key: secret12
    
  The variable key now contains: "secret12"

WHY 8 BYTES SPECIFICALLY?

  DES algorithm was designed to use 64-bit keys.
  64 bits = 8 bytes (1 byte = 8 bits)
  
  8 characters × 8 bits/character = 64 bits
  
  This is a REQUIREMENT of DES - not optional!

WHAT HAPPENS:
  1. Program displays: "Enter 8-byte secret key: "
  2. User types: secret12
  3. Variable key now equals "secret12"


LINE 7-10: Key Validation
──────────────────────────────────────────────────────────────────────────────

LINES:
  # Ensure key length is 8 bytes
  if len(key) != 8:
      print("Error: Key must be exactly 8 bytes long")
      exit()

WHAT IT DOES:
  Checks if the user entered exactly 8 characters for the key. If not, shows 
  an error and stops the program.

BREAKING IT DOWN:

  Line 7: # Ensure key length is 8 bytes
    • This is a comment explaining what we're about to do

  Line 8: if len(key) != 8:
    • if: Conditional statement (only execute what follows if condition is true)
    • len(key): Gets the LENGTH (number of characters) of the key
      Example: len("secret12") = 8
      Example: len("secret1") = 7
    • !=: Not equal to (opposite of ==)
    • 8: The required length
    
    Translation: "IF the length of key is NOT equal to 8..."

  Line 9: print("Error: Key must be exactly 8 bytes long")
    • If condition is true, this line executes
    • print() displays text to the user
    • Shows an error message

  Line 10: exit()
    • Stops the program immediately
    • User cannot continue without fixing the key

CONTROL FLOW EXAMPLE:

  Scenario 1: User enters "secret12" (8 characters)
    len("secret12") = 8
    Is 8 != 8? NO
    Condition is FALSE
    Error message NOT printed
    Program continues

  Scenario 2: User enters "secret1" (7 characters)
    len("secret1") = 7
    Is 7 != 8? YES
    Condition is TRUE
    Error message printed: "Error: Key must be exactly 8 bytes long"
    Program stops with exit()

WHY THIS VALIDATION?

  DES algorithm REQUIRES exactly 8 bytes:
    • If key is shorter: algorithm fails
    • If key is longer: algorithm might fail or truncate
    • If key is exactly 8: algorithm works perfectly
  
  This validation prevents cryptographic errors.

WHAT IS exit()?

  exit() is a Python function that stops the program.
  It's like pressing the emergency stop button.
  
  Why stop the program?
    • Don't proceed with invalid key
    • Make user aware of the error
    • Prevent encrypting with wrong key


LINE 12-16: Create DES Object
──────────────────────────────────────────────────────────────────────────────

LINES:
  # Step 2: Create DES object
  des = pyDes.des(
      key,
      pyDes.ECB,
      padmode=pyDes.PAD_PKCS5
  )

WHAT IT DOES:
  Creates a DES encryption object configured with our key, mode, and padding.

WHAT IS AN "OBJECT"?

  An object is like a machine that does encryption for us.
  
  Think of it like a vending machine:
  - You give it money and a selection
  - It returns the snack
  - Same vending machine can do this repeatedly
  
  DES object:
  - You give it plaintext
  - It returns ciphertext
  - You can use it repeatedly

BREAKING DOWN pyDes.des():

  pyDes.des( ) is a function that creates DES encryption object
  
  Parameter 1: key
    • The secret key to use for encryption
    • We pass our variable "key" which contains "secret12"
    • DES will use this for all encryption operations
  
  Parameter 2: pyDes.ECB
    • ECB stands for "Electronic Code Book"
    • This is the MODE of operation (how DES processes multiple blocks)
    • ECB mode: Each 8-byte block encrypted independently
    • Simplest mode, but has weaknesses (same plaintext → same ciphertext)
    
    Alternative modes:
      • CBC: Cipher Block Chaining (more secure)
      • CFB: Cipher Feedback
      • OFB: Output Feedback
      • CTR: Counter
  
  Parameter 3: padmode=pyDes.PAD_PKCS5
    • PKCS5 is a PADDING SCHEME
    • Padding is needed because DES works on 8-byte blocks
    • If plaintext isn't multiple of 8 bytes, we need to pad it
    
    How PKCS5 padding works:
      Plaintext: "Hello" (5 bytes)
      Needed: 8 - 5 = 3 bytes of padding
      Padded: "Hello" + [0x03, 0x03, 0x03]
      (Three bytes, each with value 3)
      
      Now it's 8 bytes and DES can process it.
    
    Alternative padding schemes:
      • PAD_NORMAL: Different padding style
      • No padding: For aligned data only

WHAT HAPPENS WHEN THIS RUNS:

  Example:
    key = "secret12"
    des = pyDes.des("secret12", pyDes.ECB, padmode=pyDes.PAD_PKCS5)
  
  The DES machine is now:
    • Configured with key "secret12"
    • Using ECB mode
    • Will pad with PKCS5 scheme
  
  The variable "des" now contains this configured DES object.

ANALOGY:

  Like configuring a combination lock:
    lock = Lock(combination="secret12", type="digital")
    
  Now the lock is set up and ready to lock/unlock things.

WHY MULTIPLE LINES?

  The code is split across 5 lines for readability:
    des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
  
  Could be written on one line but is clearer on multiple lines:
    des = pyDes.des(
        key,
        pyDes.ECB,
        padmode=pyDes.PAD_PKCS5
    )


LINE 18: # Step 3: Encrypt the plaintext
──────────────────────────────────────────────────────────────────────────────

Just a comment explaining what we're about to do.


LINE 19: ciphertext = des.encrypt(plaintext)
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  Uses the DES object to encrypt the plaintext, stores result in ciphertext.

BREAKING IT DOWN:

  des.encrypt(plaintext)
    • des: The DES object we created earlier
    • .encrypt(): A method (function) of the DES object
    • (plaintext): We pass our plaintext to it
    
    What happens:
      1. DES takes plaintext (e.g., "Hello123")
      2. Applies all 16 Feistel rounds with the key
      3. Returns encrypted bytes (binary data)
  
  ciphertext = ...
    • Stores the encrypted result in variable "ciphertext"

WHAT IS .encrypt()?

  A method is a function that belongs to an object.
  
  Analogy: A vending machine has methods:
    vending_machine.drop_item()
    vending_machine.take_money()
    vending_machine.dispense()
  
  DES object has methods:
    des.encrypt()
    des.decrypt()
  
  We call the method using: object.method()

EXAMPLE WALKTHROUGH:

  Before: plaintext = "Hello123"
  
  Run: ciphertext = des.encrypt(plaintext)
  
  Inside des.encrypt():
    1. Pad "Hello123" to 16 bytes with PKCS5
    2. Apply initial permutation
    3. Split into left and right halves
    4. Do 16 rounds of Feistel operations
    5. Apply final permutation
    6. Return encrypted bytes
  
  After: ciphertext = b'\xa7\xf2\xb3\xc1\xd4\xe5\xf6\xa8'
  (This is binary/bytes data, looks like gibberish)

WHAT IS ciphertext?

  ciphertext is BYTES (binary data), not a string.
  
  Difference:
    String: "Hello" - readable text
    Bytes: b'\xa7\xf2\xb3' - binary data, not human-readable
  
  DES returns bytes because encrypted data is random binary.

DATA TYPE:

  plaintext = STRING ("Hello123")
  ciphertext = BYTES (b'\xa7\xf2\xb3\xc1...')


LINE 21: print("\nEncrypted Ciphertext:", ciphertext)
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  Displays the encrypted ciphertext to the user.

BREAKING IT DOWN:

  print(): Built-in function that displays text
  
  "\nEncrypted Ciphertext:"
    • \n: Newline (starts on new line)
    • "Encrypted Ciphertext:": The label text
  
  ciphertext: The variable containing encrypted data

EXAMPLE OUTPUT:

  Program displays:
    
    Encrypted Ciphertext: b'\xa7\xf2\xb3\xc1\xd4\xe5\xf6\xa8'

WHAT DOES b' ' MEAN?

  b'...' indicates BYTES (binary data)
  
  Each \xHH is a hexadecimal representation of one byte:
    \xa7 = byte with hex value a7 = decimal 167
    \xf2 = byte with hex value f2 = decimal 242


LINE 23: # Step 5: Decrypt the ciphertext
──────────────────────────────────────────────────────────────────────────────

Just a comment (Note: step numbering skips 4 in comments, but not critical).


LINE 24: decrypted_text = des.decrypt(ciphertext)
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  Uses the DES object to decrypt the ciphertext back to plaintext.

BREAKING IT DOWN:

  des.decrypt(ciphertext)
    • des: The DES object (same one used for encryption)
    • .decrypt(): Decryption method
    • (ciphertext): Pass encrypted data
    
    What happens:
      1. DES takes ciphertext (binary data)
      2. Applies same 16 Feistel rounds BUT with keys in REVERSE order
      3. Returns decrypted plaintext as bytes
  
  decrypted_text = ...
    • Stores the decrypted result

WHY REVERSE KEY ORDER?

  DES is SYMMETRIC:
    • Same algorithm for encryption and decryption
    • Only difference: key order is reversed
    
  This is why DES works:
    Encrypt with key: K1, K2, ..., K16
    Decrypt with key: K16, K15, ..., K1
    Result: Original plaintext recovered

EXAMPLE WALKTHROUGH:

  Before: ciphertext = b'\xa7\xf2\xb3\xc1\xd4\xe5\xf6\xa8'
  
  Run: decrypted_text = des.decrypt(ciphertext)
  
  Inside des.decrypt():
    1. Apply initial permutation to ciphertext
    2. Split into left and right halves
    3. Do 16 rounds with reversed keys
    4. Apply final permutation
    5. Remove PKCS5 padding
    6. Return plaintext as bytes
  
  After: decrypted_text = b'Hello123'
  (Still bytes, but now contains readable text)

IMPORTANT NOTE:

  decrypted_text is BYTES, not STRING.
  
  bytes: b'Hello123'
  string: 'Hello123'
  
  We need to convert bytes to string for display.


LINE 26: print("Decrypted Plaintext:", decrypted_text.decode())
──────────────────────────────────────────────────────────────────────────────

WHAT IT DOES:
  Displays the decrypted plaintext in readable form.

BREAKING IT DOWN:

  decrypted_text.decode()
    • decrypted_text: The bytes variable from previous step
    • .decode(): A method that converts BYTES to STRING
    • No parameters: Uses UTF-8 encoding by default
    
    Example:
      Input: b'Hello123'
      Output: 'Hello123'
      (bytes converted to string)

WHY USE .decode()?

  DES returns bytes, but we want to display readable text.
  
  Without .decode():
    print(b'Hello123')  → displays: b'Hello123'
    (shows the bytes notation)
  
  With .decode():
    print('Hello123')   → displays: Hello123
    (shows the actual text)

EXAMPLE OUTPUT:

  Program displays:
    
    Decrypted Plaintext: Hello123

WHAT IS UTF-8?

  UTF-8 is a character encoding (way to convert bytes to characters).
  
  When we .decode() bytes, Python needs to know which encoding to use.
  UTF-8 is the standard, so Python assumes it if not specified.
  
  Example:
    b'Hello' in UTF-8 → 'Hello'
    (byte sequence converts to characters)


================================================================================
SECTION 4: UNDERSTANDING EACH SECTION
================================================================================

THE PROGRAM HAS 6 LOGICAL SECTIONS

Section 1: IMPORT LIBRARY
  Line 1: import pyDes
  Purpose: Load the DES encryption library

Section 2: GET USER INPUT
  Lines 4-5: Get plaintext and key from user
  Purpose: Collect data from user

Section 3: VALIDATE INPUT
  Lines 7-10: Check that key is exactly 8 bytes
  Purpose: Ensure DES requirements are met

Section 4: SETUP ENCRYPTION
  Lines 12-16: Create DES object with configuration
  Purpose: Prepare encryption machine

Section 5: ENCRYPT DATA
  Line 19: Encrypt the plaintext
  Line 21: Display ciphertext
  Purpose: Convert readable text to gibberish

Section 6: DECRYPT DATA
  Line 24: Decrypt the ciphertext
  Line 26: Display decrypted text
  Purpose: Verify that encryption works (recover original)

FLOW DIAGRAM:

  START
    ↓
  [Import Library]
    ↓
  [Get Plaintext from User]
    ↓
  [Get Key from User]
    ↓
  [Validate Key Length = 8]
    ├─ NO → [Show Error, Exit]
    └─ YES ↓
  [Create DES Object]
    ↓
  [Encrypt Plaintext]
    ↓
  [Display Ciphertext]
    ↓
  [Decrypt Ciphertext]
    ↓
  [Display Plaintext]
    ↓
  END

================================================================================
SECTION 5: HOW THE PROGRAM WORKS
================================================================================

STEP-BY-STEP EXECUTION

Step 1: USER STARTS PROGRAM
  $ python sample.py
  
  Python reads the file and starts executing line 1.

Step 2: IMPORT LIBRARY
  Line 1: import pyDes
  
  Result: pyDes functions are now available.

Step 3: PROMPT FOR PLAINTEXT
  Line 4: plaintext = input("Enter the plaintext message: ")
  
  Display: "Enter the plaintext message: "
  User types: "Hello World"
  Variable plaintext = "Hello World"

Step 4: PROMPT FOR KEY
  Line 5: key = input("Enter 8-byte secret key: ")
  
  Display: "Enter 8-byte secret key: "
  User types: "mySecret"
  Variable key = "mySecret"

Step 5: VALIDATE KEY
  Line 8: if len(key) != 8:
  
  Check: Does "mySecret" have 8 characters?
  Count: m-y-S-e-c-r-e-t = 8 characters ✓
  Result: Condition is FALSE, skip error, continue

Step 6: CREATE DES OBJECT
  Lines 12-16: des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
  
  Create encryption machine configured with:
    - Key: "mySecret"
    - Mode: ECB
    - Padding: PKCS5
  
  Variable des = DES object ready to encrypt/decrypt

Step 7: ENCRYPT PLAINTEXT
  Line 19: ciphertext = des.encrypt(plaintext)
  
  Input: "Hello World" (11 characters)
  Process:
    - Pad to 16 bytes (8 + 8): "Hello World" + 5 padding bytes
    - Apply DES algorithm with key "mySecret"
    - Get back encrypted binary data
  
  Result: ciphertext = b'\x8c\xfb\x45\x22\x91\xd3\xa7\x41\x2e\xb5\x88\x3f\x21\x0c\x19\x67'

Step 8: DISPLAY CIPHERTEXT
  Line 21: print("\nEncrypted Ciphertext:", ciphertext)
  
  Display:
    Encrypted Ciphertext: b'\x8c\xfb\x45\x22\x91\xd3\xa7\x41\x2e\xb5\x88\x3f\x21\x0c\x19\x67'

Step 9: DECRYPT CIPHERTEXT
  Line 24: decrypted_text = des.decrypt(ciphertext)
  
  Input: b'\x8c\xfb\x45...' (16 bytes of encrypted data)
  Process:
    - Apply DES decryption with same key "mySecret"
    - Use keys in REVERSE order (this is the magic!)
    - Remove PKCS5 padding
    - Get back original text as bytes
  
  Result: decrypted_text = b'Hello World'

Step 10: DISPLAY PLAINTEXT
  Line 26: print("Decrypted Plaintext:", decrypted_text.decode())
  
  Display:
    Decrypted Plaintext: Hello World

Step 11: PROGRAM ENDS
  All lines executed, program terminates.

COMPLETE OUTPUT EXAMPLE:

  $ python sample.py
  
  Enter the plaintext message: Hello World
  Enter 8-byte secret key: mySecret
  
  Encrypted Ciphertext: b'\x8c\xfb\x45\x22\x91\xd3\xa7\x41\x2e\xb5\x88\x3f\x21\x0c\x19\x67'
  Decrypted Plaintext: Hello World

WHAT JUST HAPPENED?

  1. User provided plaintext: "Hello World"
  2. User provided key: "mySecret"
  3. Program encrypted plaintext to unreadable binary
  4. Program decrypted binary back to original plaintext
  5. Original plaintext matches decrypted plaintext ✓

This proves that symmetric encryption works!

================================================================================
SECTION 6: COMPLETE CODE WALKTHROUGH WITH EXAMPLES
================================================================================

EXAMPLE 1: BASIC ENCRYPTION

INPUT:
  Plaintext: "Python"
  Key: "test1234"

CODE EXECUTION:

  Line 1: import pyDes
    → Load DES library
  
  Line 4: plaintext = input("Enter the plaintext message: ")
    → User enters "Python"
    → plaintext = "Python"
  
  Line 5: key = input("Enter 8-byte secret key: ")
    → User enters "test1234"
    → key = "test1234"
  
  Line 8: if len(key) != 8:
    → len("test1234") = 8
    → Is 8 != 8? NO
    → Skip error, continue
  
  Lines 12-16: des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
    → Create DES with key "test1234"
  
  Line 19: ciphertext = des.encrypt(plaintext)
    → Encrypt "Python" (6 bytes)
    → Add 2 bytes padding: "Python" + [0x02, 0x02]
    → Apply DES encryption
    → Return: b'\x4a\x7d\x2b\xe1\x5f\x88\x3c\x92'
  
  Line 21: print("\nEncrypted Ciphertext:", ciphertext)
    → Display: Encrypted Ciphertext: b'\x4a\x7d\x2b\xe1\x5f\x88\x3c\x92'
  
  Line 24: decrypted_text = des.decrypt(ciphertext)
    → Decrypt encrypted data
    → Apply reverse DES algorithm
    → Return: b'Python'
  
  Line 26: print("Decrypted Plaintext:", decrypted_text.decode())
    → Display: Decrypted Plaintext: Python

OUTPUT:

  Enter the plaintext message: Python
  Enter 8-byte secret key: test1234
  
  Encrypted Ciphertext: b'\x4a\x7d\x2b\xe1\x5f\x88\x3c\x92'
  Decrypted Plaintext: Python

EXAMPLE 2: ENCRYPTION WITH SPECIAL CHARACTERS

INPUT:
  Plaintext: "Hello@123!#"
  Key: "sectest!"

CODE EXECUTION:

  plaintext = "Hello@123!#" (11 characters)
  key = "sectest!" (8 characters)
  
  Validation: len("sectest!") = 8 ✓ PASS
  
  DES created with key "sectest!"
  
  Encryption:
    Input: "Hello@123!#" (11 bytes)
    Padding needed: 8 - (11 % 8) = 8 - 3 = 5
    Padded: "Hello@123!#" + [0x05, 0x05, 0x05, 0x05, 0x05]
    (Now 16 bytes = 2 blocks of 8)
    
    Block 1: "Hello@123" → encrypt → binary output
    Block 2: "!#" + 5 padding → encrypt → binary output
    
    Final ciphertext: b'\x5f\x2e\x91\x7d\x4c\x3a\x8b\xe5\xd2\x1f\x7c\x8e\x6b\x5a\x23\x91'

OUTPUT:

  Encrypted Ciphertext: b'\x5f\x2e\x91\x7d\x4c\x3a\x8b\xe5\xd2\x1f\x7c\x8e\x6b\x5a\x23\x91'
  Decrypted Plaintext: Hello@123!#

EXAMPLE 3: ERROR CASE - INVALID KEY

INPUT:
  Plaintext: "Test"
  Key: "short" (only 5 characters)

CODE EXECUTION:

  plaintext = "Test"
  key = "short"
  
  Line 8: if len(key) != 8:
    → len("short") = 5
    → Is 5 != 8? YES
    → Condition is TRUE
  
  Line 9: print("Error: Key must be exactly 8 bytes long")
    → Display error message
  
  Line 10: exit()
    → Stop program immediately

OUTPUT:

  Enter the plaintext message: Test
  Enter 8-byte secret key: short
  Error: Key must be exactly 8 bytes long
  (Program terminates)

================================================================================
SECTION 7: COMMON ERRORS AND SOLUTIONS
================================================================================

ERROR 1: ModuleNotFoundError: No module named 'pyDes'
──────────────────────────────────────────────────────────────────────────────

WHAT IT MEANS:
  Python cannot find the pyDes library.

WHY IT HAPPENS:
  • pyDes is not installed on your computer
  • Python is looking in wrong place
  • Wrong Python version used

SOLUTION 1: Install pyDes
  pip install pyDes
  
  Or on Windows:
  python -m pip install pyDes

SOLUTION 2: Check if installed
  pip list | grep pyDes
  
  If not listed, install it.

SOLUTION 3: Use specific Python
  python3 -m pip install pyDes


ERROR 2: Error: Key must be exactly 8 bytes long
──────────────────────────────────────────────────────────────────────────────

WHAT IT MEANS:
  You entered a key that's not exactly 8 characters.

WHY IT HAPPENS:
  • Typed too short: "secret1" (7 characters)
  • Typed too long: "secret123" (9 characters)
  • Included spaces: "secret 12" (9 characters with space)

SOLUTION:
  Count your key:
    "password" = p-a-s-s-w-o-r-d = 8 ✓
    "test1234" = t-e-s-t-1-2-3-4 = 8 ✓
    "mykey123" = m-y-k-e-y-1-2-3 = 8 ✓
    
  Make sure it's EXACTLY 8 characters.


ERROR 3: TypeError: argument 1 must be bytes, not str
──────────────────────────────────────────────────────────────────────────────

WHAT IT MEANS:
  Something is wrong with data types.

WHY IT HAPPENS:
  Usually if you modify the code incorrectly.

SOLUTION:
  Make sure:
  • plaintext = input(...) stays as-is
  • key = input(...) stays as-is
  • Don't try to convert to bytes manually


ERROR 4: Decrypted text looks like gibberish
──────────────────────────────────────────────────────────────────────────────

WHAT IT MEANS:
  Decryption produced wrong output.

WHY IT HAPPENS:
  • Wrong key used for decryption
  • Data was corrupted
  • Encryption/decryption mismatch

SOLUTION:
  • Make sure you use the SAME key for both
  • Don't modify ciphertext between encrypt and decrypt
  • Use exact same DES object


ERROR 5: UnicodeDecodeError
──────────────────────────────────────────────────────────────────────────────

WHAT IT MEANS:
  Cannot convert decrypted bytes to string.

WHY IT HAPPENS:
  If plaintext had special characters not in UTF-8.

SOLUTION:
  Use different encoding:
    decrypted_text.decode('latin-1')
  
  Or handle error:
    decrypted_text.decode('utf-8', errors='ignore')

================================================================================
SECTION 8: EXTENDING THE CODE
================================================================================

MODIFICATION 1: ENCRYPT MULTIPLE TIMES

ORIGINAL CODE:
  ciphertext = des.encrypt(plaintext)

EXTENDED CODE:
  ciphertext = des.encrypt(plaintext)
  
  # Encrypt again with different plaintext
  plaintext2 = input("Enter another message: ")
  ciphertext2 = des.encrypt(plaintext2)
  
  print("Ciphertext 1:", ciphertext)
  print("Ciphertext 2:", ciphertext2)

WHY:
  Same DES object can encrypt multiple messages.
  Each produces different ciphertext.


MODIFICATION 2: SAVE TO FILE

ORIGINAL CODE:
  print("Encrypted Ciphertext:", ciphertext)

EXTENDED CODE:
  # Save ciphertext to file
  with open("ciphertext.bin", "wb") as f:
      f.write(ciphertext)
  
  print("Ciphertext saved to ciphertext.bin")

WHY:
  Ciphertext is binary, better to save to file than print.
  "wb" means "write binary".


MODIFICATION 3: READ FROM FILE

EXTENDED CODE:
  # Read ciphertext from file
  with open("ciphertext.bin", "rb") as f:
      ciphertext = f.read()
  
  # Decrypt it
  decrypted_text = des.decrypt(ciphertext)
  print("Decrypted:", decrypted_text.decode())

WHY:
  If you saved ciphertext, you can decrypt it later.


MODIFICATION 4: ENCRYPT FILES

ORIGINAL CODE:
  msg = plaintext

EXTENDED CODE:
  # Read file content
  with open("message.txt", "r") as f:
      plaintext = f.read()
  
  key = input("Enter 8-byte secret key: ")
  
  # Encrypt
  des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
  ciphertext = des.encrypt(plaintext)
  
  # Save encrypted file
  with open("message.encrypted", "wb") as f:
      f.write(ciphertext)

WHY:
  Can encrypt entire files, not just text input.


MODIFICATION 5: ADD ERROR HANDLING

ORIGINAL CODE:
  plaintext = input("Enter the plaintext message: ")

EXTENDED CODE:
  try:
      plaintext = input("Enter the plaintext message: ")
      key = input("Enter 8-byte secret key: ")
      
      if len(key) != 8:
          raise ValueError("Key must be 8 bytes")
      
      des = pyDes.des(key, pyDes.ECB, padmode=pyDes.PAD_PKCS5)
      ciphertext = des.encrypt(plaintext)
      decrypted_text = des.decrypt(ciphertext)
      
      print("Success!")
      print("Encrypted:", ciphertext)
      print("Decrypted:", decrypted_text.decode())
      
  except ValueError as e:
      print(f"Error: {e}")
  except Exception as e:
      print(f"Unexpected error: {e}")

WHY:
  Handles errors gracefully instead of crashing.


MODIFICATION 6: COMMAND-LINE ARGUMENTS

ORIGINAL CODE:
  plaintext = input("Enter the plaintext message: ")
  key = input("Enter 8-byte secret key: ")

EXTENDED CODE:
  import sys
  
  if len(sys.argv) != 3:
      print("Usage: python sample.py <plaintext> <key>")
      print("Example: python sample.py 'Hello123' 'secret12'")
      sys.exit(1)
  
  plaintext = sys.argv[1]
  key = sys.argv[2]
  
  # Rest of code...

USAGE:
  python sample.py "Hello123" "secret12"

WHY:
  No need for interactive input, can automate.

================================================================================
SECTION 9: REAL-WORLD APPLICATIONS
================================================================================

HOW IS DES USED IN REAL WORLD?

1. BANKING SYSTEMS
   • DES (or 3DES) used to encrypt banking transactions
   • Credit card data protected during transmission
   • ATM communications encrypted with DES

2. SECURE COMMUNICATION
   • Old secure protocols used DES
   • Email encryption
   • VPN connections
   
3. LEGACY SYSTEMS
   • Many old systems still use DES
   • Cannot be easily replaced
   • Works fine for non-critical data

4. EDUCATIONAL PURPOSES
   • Teaching cryptography concepts
   • Understanding block ciphers
   • Learning about key management

WHY NOT MODERN ENCRYPTION?

Modern systems use AES (Advanced Encryption Standard) instead of DES because:
  • AES has 128-bit key (vs DES 56-bit)
  • Much harder to break
  • Designed for modern computers
  • Approved by NSA
  • Standard for U.S. government

DES NOW:

  ✓ Still works for learning
  ✓ Good for understanding concepts
  ✗ Not secure for real secrets
  ✗ Can be broken in hours
  ✗ Not recommended for production

WHAT SAMPLE.PY TEACHES:

This simple program demonstrates:
  1. How to use cryptographic libraries
  2. Encrypt/decrypt process
  3. Importance of key management
  4. Why validation is important
  5. How symmetric encryption works
  6. Practical cryptography implementation

NEXT STEPS:

After understanding sample.py:
  1. Learn about AES (stronger encryption)
  2. Study CBC mode (more secure than ECB)
  3. Understand key derivation functions
  4. Learn about hashing
  5. Study digital signatures
  6. Explore public-key cryptography

================================================================================
SUMMARY
================================================================================

SAMPLE.PY EXPLAINED:

Line 1: Import the DES library (pyDes)

Lines 4-5: Ask user for plaintext and secret key

Lines 8-10: Check that key is exactly 8 bytes (DES requirement)

Lines 12-16: Create DES encryption machine with key, mode, and padding

Line 19: Encrypt the plaintext using DES

Line 21: Display the encrypted ciphertext

Line 24: Decrypt the ciphertext using same key

Line 26: Display the decrypted plaintext (should match original)

KEY CONCEPTS:

  ✓ Symmetric encryption: Same key for encrypt and decrypt
  ✓ Block cipher: DES works on 8-byte blocks
  ✓ Padding: PKCS5 pads data to block size
  ✓ Modes: ECB mode processes blocks independently
  ✓ Keys: Must be exactly 8 bytes for DES
  ✓ Bytes vs Strings: Encryption produces bytes
  ✓ Validation: Check key before using
  ✓ Reversal: Decryption uses reversed keys

WHY IT WORKS:

DES algorithm is symmetric, meaning:
  • Encrypt(plaintext, key) produces ciphertext
  • Decrypt(ciphertext, key) produces plaintext
  • This only works if you use the SAME key

This simple program proves that symmetric encryption works!

================================================================================
END OF EXPLANATION
================================================================================

File: sample.py - Complete Understanding
Created: December 15, 2025
Purpose: Educational guide to DES implementation
Status: Comprehensive and ready for learning