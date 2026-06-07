# 📚 Plagiarism Detector Using String Matching Algorithms

```
DSA + Text Processing + File Handling Project
```

---

## 🚀 Project Overview

This project is an **intelligent plagiarism detection system** built using core **Data Structures and Algorithms (DSA)** concepts.

It detects plagiarism using a **multi-layer approach**:

- Exact matching using **KMP Algorithm**
- Fast substring detection using **Rabin-Karp Algorithm**
- Near-duplicate detection using **Shingling + Jaccard Similarity**
- Weighted scoring system for final decision

It supports real-world document formats like:
- TXT
- PDF
- DOCX

---

## 🎯 Objective

To build a system that:
- Detects copied content
- Detects partially modified text
- Computes plagiarism percentage
- Generates structured reports
- Helps in academic integrity verification

---

## 🧠 Algorithms Used

```
1. KMP Algorithm → Exact pattern matching
2. Rabin-Karp Algorithm → Rolling hash substring detection
3. Shingling (n-grams) → Near duplicate detection
4. Jaccard Similarity → Set-based similarity score
5. Weighted Scoring System → Final plagiarism percentage
```

---

## 🏗️ System Architecture

```
Input Documents (TXT / PDF / DOCX)
            ↓
File Reader Module
            ↓
Text Preprocessing (Normalization)
            ↓
KMP Algorithm (Exact Match Detection)
            ↓
Rabin-Karp (Sliding Window Matching)
            ↓
Shingling + Jaccard Similarity
            ↓
Scoring Engine (Weighted Model)
            ↓
Final Plagiarism Report
            ↓
Outputs + Reports Folder
```

---

## 📁 Folder Structure

```
Plagiarism-Detector-String-Matching/
│
├── documents/        # Input documents (txt, pdf, docx)
├── src/              # Core algorithm implementations
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── shingling.py
│   ├── scoring.py
│   ├── preprocess.py
│   └── file_reader.py
│
├── outputs/          # Intermediate results (debug + logs)
├── reports/          # Final plagiarism reports
├── utils/            # Helper utilities (optional extensions)
│
├── main.py           # Main execution file (pipeline controller)
├── requirements.txt  # Python dependencies
├── README.md         # Project documentation

---

## ▶️ How to Run Project

```
python main.py
```

---

## 📊 Sample Output (Terminal)

```
🚀 PLAGIARISM DETECTOR STARTED

📄 Files Loaded
🧹 Text Normalized
🔍 Running KMP...
🔍 Running Rabin-Karp...
📊 Computing Jaccard Similarity...
⚖️ Calculating Final Score...

📢 FINAL PLAGIARISM REPORT
----------------------------------
final_score: 68.4
exact_score: 15
rk_score: 8
jaccard_score: 62.5
risk_level: MEDIUM PLAGIARISM ⚠️
text_length: 180
```

---

## 📁 Output Files Generated

### 📂 outputs/
```
cleaned_1.txt
cleaned_2.txt
kmp_matches.txt
rk_matches.txt
jaccard.txt
final_result.txt
```

### 📂 reports/
```
final_report.txt
```

---

## 🔥 Key Features

- Multi-format document support (TXT / PDF / DOCX)
- Exact plagiarism detection (KMP)
- Fast pattern matching (Rabin-Karp)
- Near duplicate detection (Shingling + Jaccard)
- Weighted scoring system
- Risk classification (LOW / MEDIUM / HIGH)
- Automated report generation
- File-based output logging

---

## 📚 Learning Outcomes

- Data Structures & Algorithms (Advanced Level)
- String Matching Algorithms
- Hashing & Rolling Hash Concepts
- Text Preprocessing Pipelines
- System Design Basics
- Real-world backend architecture

---

## 🚀 Future Improvements

- FastAPI backend integration
- React dashboard UI
- Sentence-level plagiarism highlighting
- AI-based semantic detection (BERT / embeddings)
- Database storage system (MongoDB / SQL)
- Cloud deployment

---

## 👨‍💻 Author
Ayush Kumar Dubey
Student of BTech-CSE

---

## 🏆 Why this project is valuable

- Demonstrates real DSA implementation
- Shows system design thinking
- Includes multiple algorithm strategies
- Works on real-world data formats
- Suitable for internship + resume + GitHub portfolio

---

