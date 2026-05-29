"""Benchmark: string += vs list + ''.join() in to_gedcom_string()"""
import timeit, sys
sys.path.insert(0, '.')
from gedcom.parser import Parser

parser = Parser()
parser.parse_file('tests/files/Musterstammbaum.ged')
root = parser.get_root_element()


def to_gedcom_string_concat(element, recursive=False):
    result = str(element.get_level())
    if element.get_pointer() != "":
        result += ' ' + element.get_pointer()
    result += ' ' + element.get_tag()
    if element.get_value() != "":
        result += ' ' + element.get_value()
    result += '\n'
    if element.get_level() < 0:
        result = ''
    if recursive:
        for child in element.get_child_elements():
            result += to_gedcom_string_concat(child, True)
    return result


def to_gedcom_string_join(element, recursive=False):
    parts = [str(element.get_level())]
    if element.get_pointer() != "":
        parts.append(' ' + element.get_pointer())
    parts.append(' ' + element.get_tag())
    if element.get_value() != "":
        parts.append(' ' + element.get_value())
    parts.append('\n')
    result = '' if element.get_level() < 0 else ''.join(parts)
    if recursive:
        for child in element.get_child_elements():
            result += to_gedcom_string_join(child, True)
    return result


N = 500
t_concat = timeit.timeit(lambda: to_gedcom_string_concat(root, True), number=N)
t_join   = timeit.timeit(lambda: to_gedcom_string_join(root, True),   number=N)

print(f"+=     : {t_concat:.4f}s  ({t_concat/N*1000:.3f}ms per call)")
print(f"join() : {t_join:.4f}s  ({t_join/N*1000:.3f}ms per call)")
print(f"ratio  : {t_concat/t_join:.2f}x  ({'join faster' if t_join < t_concat else 'concat faster'})")

assert to_gedcom_string_concat(root, True) == to_gedcom_string_join(root, True)
print("outputs identical: OK")