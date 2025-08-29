# Let me analyze the requirements from the attached PDF and create the project structure

# Requirements Analysis
print("=== VIT Full Stack Question Paper Analysis ===")
print()

print("REQUIREMENTS:")
print("1. Build REST API (POST method) at /bfhl route")
print("2. Return: status, user_id, email, roll_number, even_numbers, odd_numbers, alphabets, special_characters, sum, concat_string")
print("3. User ID format: {full_name_ddmmyyyy} (lowercase)")
print("4. Numbers returned as strings")
print("5. Alphabets converted to uppercase")
print("6. Concatenation in reverse order with alternating caps")
print("7. Tech stack: Node.js/Python/Java (we'll use Node.js)")
print("8. Host on Vercel/Railway/Render")
print()

print("PROJECT STRUCTURE:")
print("""
full-stack-bfhl/
├── backend/
│   ├── package.json
│   ├── vercel.json
│   ├── api/
│   │   └── bfhl.js
│   └── index.js
├── frontend/
│   ├── package.json
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── components/
│   │       └── ApiTester.js
└── README.md
""")