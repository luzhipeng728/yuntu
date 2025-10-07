"""Local storage service using SQLite and JSON for caching and configuration."""

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from platformdirs import user_data_dir, user_config_dir


class StorageService:
    """Manages local storage for render jobs, logs, configs, and app settings."""

    DB_VERSION = 1

    def __init__(self) -> None:
        """Initialize storage service with platform-specific paths."""
        self.data_dir = Path(user_data_dir("CloudRenderClient", "盛世云图"))
        self.config_dir = Path(user_config_dir("CloudRenderClient", "盛世云图"))

        # Create directories if they don't exist
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.config_dir.mkdir(parents=True, exist_ok=True)

        self.db_path = self.data_dir / "cloud_render.db"
        self.config_path = self.config_dir / "app_config.json"

        # Initialize database
        self._init_db()

    def _init_db(self) -> None:
        """Initialize SQLite database with schema from data-model.md."""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        # Create schema version table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS schema_version (
                version INTEGER PRIMARY KEY,
                applied_at TEXT NOT NULL
            )
        """)

        # Check if database is already initialized
        cursor.execute("SELECT version FROM schema_version ORDER BY version DESC LIMIT 1")
        current_version = cursor.fetchone()

        if current_version is None:
            # First-time setup: create all tables
            self._create_schema(cursor)
            cursor.execute(
                "INSERT INTO schema_version (version, applied_at) VALUES (?, ?)",
                (self.DB_VERSION, datetime.now().isoformat())
            )
            conn.commit()

        conn.close()

    def _create_schema(self, cursor: sqlite3.Cursor) -> None:
        """Create database schema based on data-model.md."""

        # Render Jobs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS render_jobs (
                job_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                scene_name TEXT NOT NULL,
                software TEXT,
                renderer TEXT,
                status TEXT NOT NULL,
                progress INTEGER DEFAULT 0,
                frames_completed INTEGER DEFAULT 0,
                frames_total INTEGER DEFAULT 0,
                time_elapsed INTEGER DEFAULT 0,
                cost TEXT DEFAULT '0',
                cost_estimate TEXT,
                budget_limit TEXT,
                submitted_at TEXT NOT NULL,
                started_at TEXT,
                completed_at TEXT,
                config_json TEXT,
                error_message TEXT,
                sync_status TEXT DEFAULT 'synced'
            )
        """)

        # Create indices for render_jobs
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_jobs_user ON render_jobs(user_id)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_jobs_status ON render_jobs(status)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_jobs_submitted ON render_jobs(submitted_at DESC)"
        )

        # Assets table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS assets (
                asset_id TEXT PRIMARY KEY,
                job_id TEXT NOT NULL,
                file_path TEXT NOT NULL,
                file_name TEXT NOT NULL,
                file_size INTEGER NOT NULL,
                file_type TEXT NOT NULL,
                upload_status TEXT NOT NULL,
                upload_progress INTEGER DEFAULT 0,
                missing INTEGER DEFAULT 0,
                uploaded_at TEXT,
                FOREIGN KEY (job_id) REFERENCES render_jobs(job_id) ON DELETE CASCADE
            )
        """)

        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_assets_job ON assets(job_id)"
        )

        # Render Logs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS render_logs (
                log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                job_id TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                level TEXT NOT NULL,
                message TEXT NOT NULL,
                frame_number INTEGER,
                FOREIGN KEY (job_id) REFERENCES render_jobs(job_id) ON DELETE CASCADE
            )
        """)

        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_logs_job ON render_logs(job_id)"
        )
        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON render_logs(timestamp DESC)"
        )

        # Software Configs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS software_configs (
                config_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                config_name TEXT NOT NULL,
                software TEXT NOT NULL,
                software_version TEXT NOT NULL,
                plugins_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        cursor.execute(
            "CREATE INDEX IF NOT EXISTS idx_configs_user ON software_configs(user_id)"
        )

    def save_job_local(self, job_data: Dict[str, Any]) -> None:
        """Save or update render job in local database."""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        # Serialize config to JSON
        config_json = json.dumps(job_data.get('config', {}))

        cursor.execute("""
            INSERT OR REPLACE INTO render_jobs (
                job_id, user_id, scene_name, software, renderer, status,
                progress, frames_completed, frames_total, time_elapsed,
                cost, cost_estimate, budget_limit, submitted_at, started_at,
                completed_at, config_json, error_message, sync_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job_data['job_id'],
            job_data['user_id'],
            job_data['scene_name'],
            job_data.get('software'),
            job_data.get('renderer'),
            job_data['status'],
            job_data.get('progress', 0),
            job_data.get('frames_completed', 0),
            job_data.get('frames_total', 0),
            job_data.get('time_elapsed', 0),
            str(job_data.get('cost', '0')),
            str(job_data.get('cost_estimate')) if job_data.get('cost_estimate') else None,
            str(job_data.get('budget_limit')) if job_data.get('budget_limit') else None,
            job_data['submitted_at'],
            job_data.get('started_at'),
            job_data.get('completed_at'),
            config_json,
            job_data.get('error_message'),
            job_data.get('sync_status', 'synced')
        ))

        conn.commit()
        conn.close()

    def get_jobs_local(self, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Retrieve render jobs from local database with optional filters."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = "SELECT * FROM render_jobs WHERE 1=1"
        params: List[Any] = []

        if filters:
            if 'status' in filters:
                query += " AND status = ?"
                params.append(filters['status'])

            if 'user_id' in filters:
                query += " AND user_id = ?"
                params.append(filters['user_id'])

            if 'search' in filters:
                query += " AND (scene_name LIKE ? OR job_id LIKE ?)"
                search_term = f"%{filters['search']}%"
                params.extend([search_term, search_term])

        query += " ORDER BY submitted_at DESC"

        if 'limit' in filters:
            query += " LIMIT ?"
            params.append(filters['limit'])

        cursor.execute(query, params)
        rows = cursor.fetchall()

        jobs = []
        for row in rows:
            job = dict(row)
            # Parse config JSON
            if job.get('config_json'):
                job['config'] = json.loads(job['config_json'])
            del job['config_json']
            jobs.append(job)

        conn.close()
        return jobs

    def get_job_by_id(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a single job by ID."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM render_jobs WHERE job_id = ?", (job_id,))
        row = cursor.fetchone()

        if row:
            job = dict(row)
            if job.get('config_json'):
                job['config'] = json.loads(job['config_json'])
            del job['config_json']
            conn.close()
            return job

        conn.close()
        return None

    def delete_job_local(self, job_id: str) -> None:
        """Delete a job from local database (cascades to assets and logs)."""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        cursor.execute("DELETE FROM render_jobs WHERE job_id = ?", (job_id,))
        conn.commit()
        conn.close()

    def save_config(self, key: str, value: Any) -> None:
        """Save a configuration value to JSON file."""
        config = self._load_config_file()
        config[key] = value
        self._save_config_file(config)

    def get_config(self, key: str, default: Any = None) -> Any:
        """Retrieve a configuration value from JSON file."""
        config = self._load_config_file()
        return config.get(key, default)

    def _load_config_file(self) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def _save_config_file(self, config: Dict[str, Any]) -> None:
        """Save configuration to JSON file."""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)

    def save_app_settings(self, settings: Dict[str, Any]) -> None:
        """Save application settings to JSON config."""
        self.save_config('app_settings', settings)

    def get_app_settings(self) -> Dict[str, Any]:
        """Retrieve application settings with defaults."""
        default_settings = {
            'auto_login': False,
            'start_on_boot': False,
            'minimize_to_tray': True,
            'tray_show_status': True,
            'notification_enabled': True,
            'notification_sound': True,
            'auto_download': True,
            'download_path': str(self.data_dir / 'downloads'),
            'cache_path': str(self.data_dir / 'cache'),
            'cache_size_limit_mb': 5000,
            'theme': 'dark',
            'language': 'zh_CN'
        }

        saved_settings = self.get_config('app_settings', {})
        # Merge with defaults (saved settings override defaults)
        return {**default_settings, **saved_settings}


def init_db() -> StorageService:
    """Initialize and return StorageService instance."""
    return StorageService()
