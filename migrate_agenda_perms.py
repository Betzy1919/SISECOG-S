#!/usr/bin/env python3
"""
Migration: Add granular agenda permission columns to usuarios table.
Run once: python migrate_agenda_perms.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app
from app.extensions import db
from sqlalchemy import text

app = create_app()
with app.app_context():
    new_columns = [
        ("permiso_agenda_tablero",     "BOOLEAN DEFAULT FALSE"),
        ("permiso_agenda_ministerial", "BOOLEAN DEFAULT FALSE"),
        ("permiso_agenda_personal",    "BOOLEAN DEFAULT FALSE"),
        ("permiso_agenda_fonpesca",    "BOOLEAN DEFAULT FALSE"),
        ("permiso_agenda_regional",    "BOOLEAN DEFAULT FALSE"),
        ("permiso_agenda_ideas",       "BOOLEAN DEFAULT FALSE"),
    ]
    with db.engine.connect() as conn:
        for col_name, col_type in new_columns:
            try:
                conn.execute(text(f"ALTER TABLE usuarios ADD COLUMN IF NOT EXISTS {col_name} {col_type}"))
                conn.commit()
                print(f"  OK: {col_name}")
            except Exception as e:
                print(f"  SKIP {col_name}: {e}")
    print("Migration done.")
