import sqlite3
import os
import logging
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_name="language_courses.db"):
        """Initialize database connection and create tables if they don't exist."""
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_tables()
    
    def _create_tables(self):
        """Create necessary tables if they don't exist."""
        # Terms table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS terms (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT
        )
        ''')
        
        # Teachers table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            term_id INTEGER,
            bio TEXT,
            FOREIGN KEY (term_id) REFERENCES terms(id)
        )
        ''')
        
        # Courses table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY,
            term_id INTEGER,
            teacher_id INTEGER,
            day TEXT,
            time TEXT,
            location TEXT,
            topics TEXT,
            price INTEGER,
            FOREIGN KEY (term_id) REFERENCES terms(id),
            FOREIGN KEY (teacher_id) REFERENCES teachers(id)
        )
        ''')
        
        # Users table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            telegram_id INTEGER PRIMARY KEY,
            student_id TEXT UNIQUE,
            first_name TEXT,
            last_name TEXT,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Registrations table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER,
            student_id TEXT,
            course_id INTEGER,
            term_id INTEGER,
            teacher_id INTEGER,
            payment_type TEXT,
            payment_method TEXT,
            payment_status TEXT DEFAULT 'pending',
            first_payment_confirmed BOOLEAN DEFAULT 0,
            second_payment_confirmed BOOLEAN DEFAULT 0,
            receipt_photo_link TEXT,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (telegram_id) REFERENCES users(telegram_id),
            FOREIGN KEY (course_id) REFERENCES courses(id),
            FOREIGN KEY (term_id) REFERENCES terms(id),
            FOREIGN KEY (teacher_id) REFERENCES teachers(id)
        )
        ''')
        
        # FAQ table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS faq (
            id INTEGER PRIMARY KEY,
            question TEXT NOT NULL,
            answer TEXT NOT NULL
        )
        ''')
        
        # About info table
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS about (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
        ''')
        
        self.conn.commit()
    
    def add_sample_data(self):
        """Add sample data to the database for testing purposes."""
        # Sample terms
        terms = [
            (1, "ترم 1 زبان", "دوره مقدماتی زبان انگلیسی"),
            (2, "ترم 2 زبان", "دوره پیش‌متوسطه زبان انگلیسی"),
            (3, "ترم 3 زبان", "دوره متوسطه زبان انگلیسی"),
            (4, "ترم 4 زبان", "دوره پیشرفته زبان انگلیسی")
        ]
        self.cursor.executemany("INSERT OR IGNORE INTO terms (id, name, description) VALUES (?, ?, ?)", terms)
        
        # Sample teachers
        teachers = [
            (1, "دکتر محمدی", 1, "دکترای آموزش زبان انگلیسی از دانشگاه تهران"),
            (2, "دکتر علوی", 1, "دکترای زبان شناسی از دانشگاه شیراز"),
            (3, "استاد رضایی", 2, "کارشناسی ارشد مترجمی زبان انگلیسی"),
            (4, "دکتر صادقی", 3, "دکترای زبان و ادبیات انگلیسی"),
            (5, "استاد کریمی", 4, "مدرک DELTA از دانشگاه کمبریج")
        ]
        self.cursor.executemany("INSERT OR IGNORE INTO teachers (id, name, term_id, bio) VALUES (?, ?, ?, ?)", teachers)
        
        # Sample courses
