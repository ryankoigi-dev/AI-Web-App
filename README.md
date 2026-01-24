# 🧠 Artificial Intelligence Records Classifier

## 📌 Project Overview

The **Artificial Intelligence Records Classifier** is a web-based system designed to automatically classify administrative and institutional records into predefined categories using **machine learning techniques**. The system supports records management units by reducing manual classification effort, improving consistency, and enhancing retrieval efficiency.

This project demonstrates the application of **Artificial Intelligence in Records Management**, aligning with modern Electronic Document and Records Management Systems (EDRMS).

---

## 🎯 Objectives

* To automate classification of administrative records using AI
* To improve accuracy and consistency in record categorization
* To support digitization and automation in registry operations
* To demonstrate practical application of machine learning in records management

---

## ⚙️ System Features

### 🧠 AI-Based Classification

* Uses **TF-IDF vectorization** and **Naive Bayes algorithm**
* Automatically predicts the category of a record based on text content
* Supports categories such as:

  * Finance
  * Human Resource
  * Procurement
  * Legal
  * Academic
  * ICT

### 📂 Record Management

* Accepts textual content of records (letters, memos, emails)
* Stores classified records in a database
* Maintains a permanent classification history

### 📊 Dashboard

* Displays all classified records
* Shows predicted categories for each record
* Supports transparency and easy review

### 🌐 Web-Based Interface

* User-friendly interface built with Bootstrap
* Accessible via browser on local or hosted server

---

## 🏗 System Architecture

The system follows a **three-tier architecture**:

1. **Presentation Layer**

   * HTML + Bootstrap templates
   * User input and dashboard visualization

2. **Application Layer**

   * Flask backend
   * Machine learning inference logic

3. **Data Layer**

   * SQLite database for record storage
   * Trained ML model and vectorizer

---

## 🛠 Technologies Used

| Component            | Technology              |
| -------------------- | ----------------------- |
| Programming Language | Python                  |
| Web Framework        | Flask                   |
| Machine Learning     | Scikit-learn            |
| Text Processing      | TF-IDF                  |
| Algorithm            | Multinomial Naive Bayes |
| Database             | SQLite                  |
| Frontend             | HTML, CSS, Bootstrap    |

---

## 📁 Project Structure

```
ai-records-classifier/
│
├── app.py                  # Flask application
├── train_model.py          # AI model training script
├── model.pkl               # Trained ML model
├── vectorizer.pkl          # TF-IDF vectorizer
├── records.db              # SQLite database
│
├── templates/
│   ├── index.html          # Record classification page
│   └── dashboard.html     # Records dashboard
│
├── requirements.txt        # Dependencies
```

---

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```
git clone https://github.com/ryankoigi-dev/ai-records-classifier.git
cd ai-records-classifier
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Train the AI Model

```
python train_model.py
```

### 4️⃣ Initialize the Database

```
sqlite3 records.db
```

```sql
CREATE TABLE records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT,
    category TEXT
);
.exit
```

### 5️⃣ Run the Application

```
python app.py
```

Access via browser:

```
http://127.0.0.1:5000
```

---

## 📌 Use Cases

* Classification of incoming mail and correspondence
* Automation of registry workflows
* Support for electronic records management systems
* Digitization projects in public institutions
* Academic demonstrations of AI in information management

---

## 🔐 Limitations

* Uses sample training data (accuracy improves with more data)
* Text-based classification only (no PDF/DOCX yet)
* Single-label classification

---

## 🔮 Future Enhancements

* PDF and Word document classification
* Multi-label record categorization
* Integration with EDRMS platforms
* Role-based access control
* Email/SMS alerts for record routing
* Deep learning models (BERT, Transformers)

---

## 🎓 Academic Relevance

This project aligns with:

* Records Management and Information Technology
* Digital Transformation in Public Institutions
* Artificial Intelligence Applications
* Electronic Document and Records Management Systems (EDRMS)

It is suitable for:

* Industrial attachment/Internship projects
* Final-year undergraduate projects
* Demonstrations in registry automation

---

## 👤 Author

**Ryan Koigi Njuguna**
BSc Records Management & Information Technology
Kenyatta University

---

## 📄 License

This project is developed for educational and research purposes. Licensing may be adapted for institutional or commercial deployment.



Just tell me the next move 🚀
