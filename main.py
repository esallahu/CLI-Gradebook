from __future__ import annotations

import argparse
import logging
from pathlib import Path

from gradebook.service import GradebookService


def configure_logging() -> None:
    Path("logs").mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Gradebook CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_student = subparsers.add_parser("add-student", help="Add a student")
    add_student.add_argument("--name", required=True)

    add_course = subparsers.add_parser("add-course", help="Add a course")
    add_course.add_argument("--code", required=True)
    add_course.add_argument("--title", required=True)

    enroll = subparsers.add_parser("enroll", help="Enroll a student in a course")
    enroll.add_argument("--student-id", type=int, required=True)
    enroll.add_argument("--course", required=True)

    add_grade = subparsers.add_parser("add-grade", help="Add a grade")
    add_grade.add_argument("--student-id", type=int, required=True)
    add_grade.add_argument("--course", required=True)
    add_grade.add_argument("--grade", required=True)

    list_cmd = subparsers.add_parser("list", help="List records")
    list_cmd.add_argument("entity", choices=["students", "courses", "enrollments"])

    avg = subparsers.add_parser("avg", help="Compute average for one course")
    avg.add_argument("--student-id", type=int, required=True)
    avg.add_argument("--course", required=True)

    gpa = subparsers.add_parser("gpa", help="Compute GPA across courses")
    gpa.add_argument("--student-id", type=int, required=True)

    return parser


def main() -> None:
    configure_logging()
    parser = build_parser()
    args = parser.parse_args()
    service = GradebookService()

    try:
        if args.command == "add-student":
            student = service.add_student(args.name)
            print(f"Added {student}")
        elif args.command == "add-course":
            course = service.add_course(args.code, args.title)
            print(f"Added {course}")
        elif args.command == "enroll":
            enrollment = service.enroll(args.student_id, args.course)
            print(f"Enrolled {enrollment}")
        elif args.command == "add-grade":
            grade = service.add_grade(args.student_id, args.course, args.grade)
            print(f"Added grade {grade:.2f}")
        elif args.command == "list":
            if args.entity == "students":
                for item in service.list_students():
                    print(item)
            elif args.entity == "courses":
                for item in service.list_courses():
                    print(item)
            elif args.entity == "enrollments":
                for item in service.list_enrollments():
                    print(item)
        elif args.command == "avg":
            average = service.compute_average(args.student_id, args.course)
            print(f"Average: {average:.2f}")
        elif args.command == "gpa":
            gpa_value = service.compute_gpa(args.student_id)
            print(f"GPA: {gpa_value:.2f}")
    except ValueError as error:
        logging.exception("User-facing error")
        print(f"[ERROR] {error}")


if __name__ == "__main__":
    main()

