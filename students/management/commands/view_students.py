from django.core.management.base import BaseCommand
from students.mongodb import get_all_students


class Command(BaseCommand):
    help = 'Display all students in the database'

    def handle(self, *args, **options):
        students = get_all_students()
        
        if not students:
            self.stdout.write(self.style.WARNING('No students found in the database.'))
            return
        
        self.stdout.write(self.style.SUCCESS(f'\n=== Found {len(students)} student(s) ===\n'))
        
        for idx, student in enumerate(students, 1):
            self.stdout.write(self.style.HTTP_INFO(f'\n--- Student #{idx} ---'))
            self.stdout.write(f"ID:              {student.get('id', 'N/A')}")
            self.stdout.write(f"Name:            {student.get('name', 'N/A')}")
            self.stdout.write(f"Email:           {student.get('email', 'N/A')}")
            self.stdout.write(f"Phone:           {student.get('phone', 'N/A')}")
            self.stdout.write(f"Course:          {student.get('course', 'N/A')}")
            self.stdout.write(f"Grade:           {student.get('grade', 'N/A')}")
            self.stdout.write(f"Enrollment Date: {student.get('enrollment_date', 'N/A')}")
        
        self.stdout.write(self.style.SUCCESS(f'\n=== End of list ===\n'))

