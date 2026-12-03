from students.models import Student


students = [
    ("Rahul Sharma", "rahul@gmail.com", 23, "Data Science"),
    ("Priya Patil", "priya@example.com", 21, "Computer Science"),
    ("Amit Deshmukh", "amit@example.com", 23, "Mechanical Engineering"),
    ("Sneha Joshi", "sneha@example.com", 20, "Information Technology"),
    ("Rohan Kulkarni", "rohan@example.com", 22, "Computer Science"),
    ("Neha Shah", "neha@example.com", 21, "Electronics"),
    ("Aditya Pawar", "aditya@example.com", 24, "Civil Engineering"),
    ("Pooja Jadhav", "pooja@example.com", 22, "Information Technology"),
    ("Vikram More", "vikram@example.com", 23, "Mechanical Engineering"),
    ("Anjali Gupta", "anjali@example.com", 20, "Computer Science"),
    ("Karan Mehta", "karan@example.com", 25, "Data Science"),
    ("Sakshi Shinde", "sakshi@example.com", 21, "Data Science"),
    ("Akash Yadav", "akash@example.com", 22, "Electronics"),
    ("Riya Verma", "riya@example.com", 20, "Information Technology"),
    ("Omkar Naik", "omkar@example.com", 24, "Computer Science"),
    ("Arjun Sharma", "arjun@example.com", 21, "Computer Science"),
    ("Isha Patil", "isha@example.com", 22, "Data Science"),
    ("Siddharth Joshi", "siddharth@example.com", 24, "Mechanical Engineering"),
    ("Kavya Desai", "kavya@example.com", 19, "Information Technology"),
    ("Atharva Shinde", "atharva@example.com", 23, "Electronics"),
    ("Meera Kulkarni", "meera@example.com", 20, "Data Science"),
    ("Yash Jadhav", "yash@example.com", 25, "Civil Engineering"),
    ("Ananya Shah", "ananya@example.com", 22, "Computer Science"),
    ("Pranav More", "pranav@example.com", 24, "Artificial Intelligence"),
    ("Rutuja Pawar", "rutuja@example.com", 21, "Cyber Security"),
    ("Harsh Gupta", "harsh@example.com", 23, "Data Science"),
    ("Aditi Naik", "aditi@example.com", 20, "Artificial Intelligence"),
    ("Nikhil Verma", "nikhil@example.com", 26, "Mechanical Engineering"),
    ("Shreya Mehta", "shreya@example.com", 22, "Cyber Security"),
    ("Vedant Rao", "vedant@example.com", 24, "Computer Science"),
]


for name, email, age, course in students:

    student, created = Student.objects.get_or_create(
        email=email,
        defaults={
            "name": name,
            "age": age,
            "course": course
        }
    )

    if created:
        print(f"Created: {student.name}")
    else:
        print(f"Already exists: {student.name}")


print(f"Total students: {Student.objects.count()}")