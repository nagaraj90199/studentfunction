import pytest
from Student import student_details

def test_student_details():
    """Test the student_details function with valid inputs."""
    expected_output = (
        "Student Name: nagaraj\n"
        "Student ID: S102\n"
        "Course Enrolled: BCA\n"
        "Academic Year: 2025\n"
    )
    result = student_details("nagaraj", "S102", "BCA", "2025")
    assert result == expected_output

def test_student_details_different_data():
    """Test with different student data."""
    expected_output = (
        "Student Name: Alice Smith\n"
        "Student ID: S103\n"
        "Course Enrolled: Computer Science\n"
        "Academic Year: 2024\n"
    )
    result = student_details("Alice Smith", "S103", "Computer Science", "2024")
    assert result == expected_output

def test_student_details_empty_fields():
    """Test with empty fields to ensure function handles them gracefully."""
    expected_output = (
        "Student Name: \n"
        "Student ID: \n"
        "Course Enrolled: \n"
        "Academic Year: \n"
    )
    result = student_details("", "", "", "")
    assert result == expected_output

if __name__ == "__main__":
    # Run tests when script is executed directly
    pytest.main([__file__, "-v"])