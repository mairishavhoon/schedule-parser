import psycopg
from models import ScheduleExtraction
from psycopg.rows import dict_row

DB_CONN = "dbname=schedule_db user=rishav host=localhost"

def init_db():
    with psycopg.connect(DB_CONN) as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS shifts (
                    id SERIAL PRIMARY KEY,
                    employee_name TEXT NOT NULL,
                    calendar_week TEXT,
                    shift_date TEXT NOT NULL,
                    day_of_week TEXT NOT NULL,
                    start_time TEXT,
                    end_time TEXT,
                    pause_minutes INT DEFAULT 0,
                    is_off BOOLEAN DEFAULT FALSE,
                    UNIQUE(employee_name, shift_date)
                );
            """)
        conn.commit()

def save_schedule(extraction: ScheduleExtraction):
    init_db()
    with psycopg.connect(DB_CONN) as conn:
        with conn.cursor() as cur:
            for week in extraction.weeks:
                for s in week.shifts:
                    cur.execute("""
                        INSERT INTO shifts (
                            employee_name, calendar_week, shift_date,
                            day_of_week, start_time, end_time, pause_minutes, is_off
                        )
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (employee_name, shift_date) DO UPDATE SET
                            start_time = EXCLUDED.start_time,
                            end_time = EXCLUDED.end_time,
                            pause_minutes = EXCLUDED.pause_minutes,
                            is_off = EXCLUDED.is_off;
                    """, (
                        extraction.employee_name,
                        week.calendar_week,
                        s.date,
                        s.day_of_week,
                        s.start_time,
                        s.end_time,
                        s.pause_minutes,
                        s.is_off
                    ))
        conn.commit()

def get_all_shifts():
    init_db()
    with psycopg.connect(DB_CONN, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM shifts ORDER BY shift_date ASC;")
            return cur.fetchall()