from pathlib import Path
from example import reverse

def get_test_data_path(filename):
    return Path(__file__).parent / "test_data" / filename

def read_file(filename):
    return get_test_data_path(filename).read_text()

def test_reverse_file():
     input_text = read_file('input.txt')
     expected = read_file('expected.txt')
     actual = reverse(input_text)

     assert actual == expected