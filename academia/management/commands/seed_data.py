from django.core.management.base import BaseCommand
from academia.models import Student, Course, Enrollment


STUDENTS = [
    ("Ana Garcia Lopez", "ana.garcia@universidad.mx"),
    ("Carlos Martinez Ruiz", "carlos.martinez@universidad.mx"),
    ("Sofia Hernandez Cruz", "sofia.hernandez@universidad.mx"),
    ("Luis Ramirez Torres", "luis.ramirez@universidad.mx"),
    ("Valeria Morales Vega", "valeria.morales@universidad.mx"),
    ("Diego Sanchez Pena", "diego.sanchez@universidad.mx"),
    ("Isabella Flores Reyes", "isabella.flores@universidad.mx"),
    ("Andres Lopez Guzman", "andres.lopez@universidad.mx"),
    ("Camila Diaz Mendoza", "camila.diaz@universidad.mx"),
    ("Rodrigo Castro Jimenez", "rodrigo.castro@universidad.mx"),
]

COURSES = [
    ("Programacion Orientada a Objetos", 8, "Dr. Juan Perez"),
    ("Bases de Datos Avanzadas", 6, "Dra. Maria Gonzalez"),
    ("Desarrollo Web Full Stack", 10, "Ing. Roberto Silva"),
    ("Inteligencia Artificial", 8, "Dr. Alejandro Reyes"),
    ("Redes y Comunicaciones", 6, "Dra. Laura Mendez"),
]


class Command(BaseCommand):
    help = 'Carga datos de prueba'

    def handle(self, *args, **kwargs):
        self.stdout.write("Limpiando datos anteriores...")
        Enrollment.objects.all().delete()
        Student.objects.all().delete()
        Course.objects.all().delete()

        self.stdout.write("Creando estudiantes...")
        students = []
        for name, email in STUDENTS:
            s = Student.objects.create(name=name, email=email)
            students.append(s)
            self.stdout.write(f"  + {name}")

        self.stdout.write("Creando cursos...")
        courses = []
        for name, credits, professor in COURSES:
            c = Course.objects.create(name=name, credits=credits, professor=professor)
            courses.append(c)
            self.stdout.write(f"  + {name}")

        self.stdout.write("Creando inscripciones...")
        pairs = [
            (0,0),(0,1),(0,2),(0,3),
            (1,0),(1,1),(1,2),(1,4),
            (2,0),(2,2),(2,3),(2,4),
            (3,1),(3,2),(3,3),
            (4,0),(4,1),(4,4),
            (5,2),(5,3),
        ]
        grades = [95,88,72,91,65,78,83,96,55,89,74,92,61,87,79,93,68,85,77,98]

        for i, (si, ci) in enumerate(pairs):
            Enrollment.objects.create(
                student=students[si],
                course=courses[ci],
                final_grade=grades[i]
            )
            self.stdout.write(f"  + {students[si].name} -> {courses[ci].name} (nota: {grades[i]})")

        self.stdout.write(self.style.SUCCESS("LISTO: 10 estudiantes, 5 cursos, 20 inscripciones."))