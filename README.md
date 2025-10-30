# Study Helper

A simple **command-line app** to revise Python fundamentals through flashcards.  
You can **add**, **list**, **delete**, and **quiz** yourself on questions stored in a JSON file.


## Features
- **Load** flashcards from a JSON file  
- **List**, **add**, and **delete** cards  
- **Quiz mode** with case-insensitive checking  
- **Session stats** showing correct and total answers  


## ⚙️ Getting Started

```bash
git clone https://github.com/loklokyuen/study_helper.git
cd study_helper
python study_helper.py
```

Make sure a file named **flashcards.json** exists in the same folder.

Example content:
```json
[
	{
		"question": "What is the result of 7 // 3?",
		"answer": "2",
		"tag": "Arithmetic operations"
	},
	{
		"question": "What does dict.get('x', 0) return if 'x' is not a key?",
		"answer": "0",
		"tag": "Methods on Collections"
	}
]
```


## Usage

Run the program and choose from:
1. **List cards**  
2. **Add card**  
3. **Delete card**  
4. **Quiz me**  
5. **Show stats**  
6. **Exit**

Example session:
```
Question: What is the output of 3 * 'ab'?
Your answer: ababab
Correct!
```

