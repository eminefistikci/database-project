import sqlite3
import os

def init_db():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Veritabanını database klasörünün içinde tutuyoruz
    db_path = os.path.join(base_dir, 'academic.db')
    
    if os.path.exists(db_path):
        try:
            os.remove(db_path)
            print("Old database file removed for schema synchronization.")
        except PermissionError:
            print("Warning: Could not delete database file. clear connections first.")
            return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 1. STUDENTS [cite: 6]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS STUDENTS (
            Id TEXT PRIMARY KEY,
            Fname TEXT NOT NULL,
            Lname TEXT NOT NULL,
            Year INTEGER NOT NULL
        )
    ''')

    # 2. INSTRUCTORS [cite: 11]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS INSTRUCTORS (
            Id TEXT PRIMARY KEY,
            Fname TEXT NOT NULL,
            Lname TEXT NOT NULL,
            Department TEXT NOT NULL
        )
    ''')

    # 3. COURSES [cite: 18]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS COURSES (
            Id TEXT PRIMARY KEY,
            Cname TEXT NOT NULL,
            Ins_id TEXT,
            Credit INTEGER NOT NULL,
            FOREIGN KEY (Ins_id) REFERENCES INSTRUCTORS(Id) ON DELETE SET NULL
        )
    ''')

    # 4. ENROLLMENT [cite: 31, 54]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ENROLLMENT (
            Student_id TEXT NOT NULL,
            Course_id TEXT NOT NULL,
            PRIMARY KEY (Student_id, Course_id),
            FOREIGN KEY (Student_id) REFERENCES STUDENTS(Id) ON DELETE CASCADE,
            FOREIGN KEY (Course_id) REFERENCES COURSES(Id) ON DELETE CASCADE
        )
    ''')

    # 5. COURSE_MATERIAL (Weak Entity) [cite: 25, 26, 30]
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS COURSE_MATERIAL (
            Material_id TEXT NOT NULL,
            Course_id TEXT NOT NULL,
            Title TEXT NOT NULL,
            Type TEXT NOT NULL,
            Url TEXT NOT NULL,
            PRIMARY KEY (Material_id, Course_id),
            FOREIGN KEY (Course_id) REFERENCES COURSES(Id) ON DELETE CASCADE
        )
    ''')

    # Orijinal PDF Verileri 
    students_data = [("245612", "Rachel", "Green", 2), ("231689", "Chandler", "Bing", 1), ("249874", "Phoebe", "Buffay", 2), ("231548", "Monica", "Cox", 1), ("235130", "Joey", "Tribbiani", 1), ("259584", "Ross", "Geller", 3)]
    instructors_data = [("501", "Walter", "White", "Science"), ("502", "Sheldon", "Cooper", "Science"), ("601", "Thomas", "Anderson", "Computer Science"), ("602", "Elliot", "Alderson", "Computer Science"), ("701", "Tony", "Stark", "Electronic"), ("603", "Alan", "Turing", "Computer Science")]
    courses_data = [("SC135", "Chemistry", "501", 4), ("SC172", "Physics", "502", 4), ("CS84", "Operating Systems", "601", 5), ("CS67", "Modeling and Simulation", "601", 5), ("CS51", "Cyber Security", "602", 5), ("EE13", "Robotics", "701", 6), ("CS23", "Linear Algebra", "603", 5), ("CS28", "Cryptography", "603", 6)]
    enrollment_data = [("245612", "SC135"), ("245612", "CS84"), ("259584", "SC172"), ("259584", "CS28"), ("259584", "CS51"), ("235130", "CS67"), ("235130", "SC135"), ("231689", "CS28"), ("231689", "EE13"), ("231689", "CS84"), ("249874", "CS23"), ("249874", "SC172"), ("249874", "CS67"), ("231548", "CS51"), ("231548", "EE13")]
    materials_data = [
        ("1", "SC135", "Periodic Table", "PDF", "https://blogmedia.testbook.com/blog/wp-content/uploads/2019/04/the-periodic-table-groups-periods-atomic-number-explained-7b24244b.pdf"),
        ("2", "SC172", "Newton's Laws", "Exam Prep", "https://www.utexas.edu/courses/ast301/textbook/ch04.pdf"),
        ("3", "CS84", "Memory Management", "PDF", "https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf"),
        ("4", "CS67", "System Dynamics", "PowerPoint", "https://www.cds.caltech.edu/~murray/books/AM08/pdf/am08-complete_28Sep12.pdf"),
        ("5", "CS51", "Firewall Configurations", "Video", "https://www.youtube.com/watch?v=kDEX1HXybrU"),
        ("6", "EE13", "Sensors and Actuators", "Video", "https://www.youtube.com/watch?v=NjWqTquS4_k"),
        ("7", "CS23", "Eigenvalues and Eigenvectors", "PDF", "https://math.berkeley.edu/~arash/54/notes/5_1.pdf"),
        ("8", "CS28", "Public Key Encryption", "PowerPoint", "https://seedsecuritylabs.org/Labs_20.04/Files/Crypto_RSA/Crypto_RSA.pdf"),
        ("9", "EE13", "Sensors and Actuators", "PowerPoint", "https://ptolemy.berkeley.edu/books/leeseshia/releases/LeeSeshia_DigitalV2_2.pdf"),
        ("10", "SC172", "Newton's Laws", "Video", "https://www.youtube.com/watch?v=kKKM8Y-u7ds")
    ]

    cursor.executemany("INSERT INTO STUDENTS VALUES (?,?,?,?);", students_data)
    cursor.executemany("INSERT INTO INSTRUCTORS VALUES (?,?,?,?);", instructors_data)
    cursor.executemany("INSERT INTO COURSES VALUES (?,?,?,?);", courses_data)
    cursor.executemany("INSERT INTO ENROLLMENT VALUES (?,?);", enrollment_data)
    cursor.executemany("INSERT INTO COURSE_MATERIAL VALUES (?,?,?,?,?);", materials_data)

    conn.commit()
    conn.close()
    print("Database initiated successfully.")

if __name__ == '__main__':
    init_db()