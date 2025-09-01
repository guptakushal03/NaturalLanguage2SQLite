import sqlite3

db_filename = "university.db"

conn = sqlite3.connect(db_filename)
cursor = conn.cursor()

# Enable foreign keys in SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

# ----------------------------
# Schema Creation
# ----------------------------
schema_sql = '''
CREATE TABLE IF NOT EXISTS professors (
    professor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    title TEXT,
    email TEXT UNIQUE NOT NULL,
    department_id INTEGER
);

CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    building TEXT,
    head_professor_id INTEGER,
    FOREIGN KEY (head_professor_id) REFERENCES professors(professor_id)
);

CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    dob TEXT,
    email TEXT UNIQUE NOT NULL,
    enrollment_year INTEGER,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE IF NOT EXISTS course_catalog (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code TEXT UNIQUE,
    title TEXT,
    description TEXT,
    credits INTEGER,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE IF NOT EXISTS course_schedule (
    schedule_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER,
    semester TEXT,
    year INTEGER,
    professor_id INTEGER,
    FOREIGN KEY (course_id) REFERENCES course_catalog(course_id),
    FOREIGN KEY (professor_id) REFERENCES professors(professor_id)
);

CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    schedule_id INTEGER,
    enrollment_date TEXT DEFAULT (date('now')),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (schedule_id) REFERENCES course_schedule(schedule_id),
    UNIQUE(student_id, schedule_id)
);

CREATE TABLE IF NOT EXISTS exams (
    exam_id INTEGER PRIMARY KEY AUTOINCREMENT,
    schedule_id INTEGER,
    exam_date TEXT,
    type TEXT,
    location TEXT,
    FOREIGN KEY (schedule_id) REFERENCES course_schedule(schedule_id)
);

CREATE TABLE IF NOT EXISTS exam_results (
    result_id INTEGER PRIMARY KEY AUTOINCREMENT,
    exam_id INTEGER,
    student_id INTEGER,
    score REAL,
    grade TEXT,
    FOREIGN KEY (exam_id) REFERENCES exams(exam_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    UNIQUE(exam_id, student_id)
);

CREATE TABLE IF NOT EXISTS projects (
    project_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    start_date TEXT,
    end_date TEXT,
    lead_professor_id INTEGER,
    funding_amount REAL,
    FOREIGN KEY (lead_professor_id) REFERENCES professors(professor_id)
);

CREATE TABLE IF NOT EXISTS publications (
    publication_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    published_on TEXT,
    journal_name TEXT,
    project_id INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

CREATE TABLE IF NOT EXISTS authorship (
    author_id INTEGER PRIMARY KEY AUTOINCREMENT,
    publication_id INTEGER,
    professor_id INTEGER,
    author_order INTEGER,
    FOREIGN KEY (publication_id) REFERENCES publications(publication_id),
    FOREIGN KEY (professor_id) REFERENCES professors(professor_id),
    UNIQUE(publication_id, professor_id)
);

CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT
);

CREATE TABLE IF NOT EXISTS audit_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    action TEXT,
    action_time TEXT DEFAULT CURRENT_TIMESTAMP,
    schema_name TEXT,
    table_name TEXT,
    record_id INTEGER,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_exam_results_score ON exam_results(score);
CREATE INDEX IF NOT EXISTS idx_enrollments_student ON enrollments(student_id);
'''

cursor.executescript(schema_sql)

# ----------------------------
# Sample Data Insertion
# ----------------------------
sample_data_sql = '''
-- Insert departments
INSERT INTO departments (name, building) VALUES ('Computer Science', 'CS Building');

-- Insert professors
INSERT INTO professors (first_name, last_name, title, email, department_id)
VALUES ('Alice', 'Smith', 'Dr.', 'alice.smith@university.edu', 1);

-- Update department head
UPDATE departments SET head_professor_id = 1 WHERE department_id = 1;

-- Insert students
INSERT INTO students (first_name, last_name, dob, email, enrollment_year, department_id)
VALUES ('John', 'Doe', '2000-05-15', 'john.doe@student.university.edu', 2022, 1);

-- Insert course into course_catalog
INSERT INTO course_catalog (course_code, title, description, credits, department_id)
VALUES ('CS101', 'Intro to Computer Science', 'Basics of CS', 4, 1);

-- Insert course_schedule
INSERT INTO course_schedule (course_id, semester, year, professor_id)
VALUES (1, 'Fall', 2023, 1);

-- Enroll student
INSERT INTO enrollments (student_id, schedule_id)
VALUES (1, 1);

-- Insert exam
INSERT INTO exams (schedule_id, exam_date, type, location)
VALUES (1, '2023-12-15', 'final', 'Room 101');

-- Insert exam result
INSERT INTO exam_results (exam_id, student_id, score, grade)
VALUES (1, 1, 90.0, 'A');

-- Insert research project
INSERT INTO projects (title, start_date, end_date, lead_professor_id, funding_amount)
VALUES ('AI Innovations', '2023-01-01', '2024-01-01', 1, 50000.0);

-- Insert publication
INSERT INTO publications (title, published_on, journal_name, project_id)
VALUES ('Deep Learning Advances', '2023-11-01', 'AI Research Quarterly', 1);

-- Insert authorship
INSERT INTO authorship (publication_id, professor_id, author_order)
VALUES (1, 1, 1);
'''

cursor.executescript(sample_data_sql)

# Finalize and close
conn.commit()
conn.close()

print(f"Database '{db_filename}' created and sample data inserted successfully.")
