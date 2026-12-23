
from src.validators import validate_file


# Creating a mock uploaded file
class MockFile:
    def __init__(self, name, size):
        self.name = name
        self.size = size


# Test 1: Valid PDF
file1 = MockFile("report.pdf", 5000)
print("Test 1:", validate_file(file1))


# Test 2: Unsupported format
file2 = MockFile("image.jpg", 5000)
print("Test 2:", validate_file(file2))


# Test 3: File exceeding 10 MB
file3 = MockFile("large.pdf", 15 * 1024 * 1024)
print("Test 3:", validate_file(file3))


# Test 4: Empty file
file4 = MockFile("empty.txt", 0)
print("Test 4:", validate_file(file4))
