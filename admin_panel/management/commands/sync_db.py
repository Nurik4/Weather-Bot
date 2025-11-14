from django.core.management.base import BaseCommand
from admin_panel.models import TelegramUser, RequestHistory
import sqlite3
import os


class Command(BaseCommand):
    help = 'Sync data from SQLite database to Django models'

    def handle(self, *args, **options):
        db_path = 'db.sqlite3'
        
        if not os.path.exists(db_path):
            self.stdout.write(self.style.ERROR(f'Database file {db_path} not found!'))
            return
        
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Sync users
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        
        synced_users = 0
        for row in users:
            user, created = TelegramUser.objects.get_or_create(
                telegram_id=row['telegram_id'],
                defaults={
                    'username': row.get('username'),
                    'first_name': row.get('first_name'),
                    'last_name': row.get('last_name'),
                }
            )
            if created:
                synced_users += 1
        
        self.stdout.write(self.style.SUCCESS(f'Synced {synced_users} new users'))
        
        # Sync request history
        cursor.execute("SELECT * FROM request_history")
        requests = cursor.fetchall()
        
        synced_requests = 0
        for row in requests:
            try:
                user = TelegramUser.objects.get(telegram_id=row['user_id'])
            except TelegramUser.DoesNotExist:
                continue
            
            request, created = RequestHistory.objects.get_or_create(
                user=user,
                user_id=row['user_id'],
                command=row['command'],
                city=row.get('city'),
                created_at=row['created_at'],
                defaults={
                    'username': row.get('username'),
                    'first_name': row.get('first_name'),
                    'response': row.get('response'),
                }
            )
            if created:
                synced_requests += 1
        
        self.stdout.write(self.style.SUCCESS(f'Synced {synced_requests} new requests'))
        conn.close()
        
        self.stdout.write(self.style.SUCCESS('Database sync completed!'))

