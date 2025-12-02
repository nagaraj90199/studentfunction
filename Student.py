def student_details(name, student_id, course_enrolled, academic_year):
    """
    Format student details into a well-structured string.
    
    Args:
        name (str): Student's full name
        student_id (str): Unique student identifier
        course_enrolled (str): Course the student is enrolled in
        academic_year (str): Academic year
    
    Returns:
        str: Formatted string containing student information
    """
    result = (
        f"Student Name: {name}\n"
        f"Student ID: {student_id}\n"
        f"Course Enrolled: {course_enrolled}\n"
        f"Academic Year: {academic_year}\n"
    )
    return result

if __name__ == "__main__":
    name = "nagaraj"
    student_id = "S102"
    course_enrolled = "BCA"
    academic_year = "2025"
    print(student_details(name, student_id, course_enrolled, academic_year))
