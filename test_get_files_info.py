from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

print(f'result for current directory: \n{get_files_info("calculator", ".")}')

print(f'result for "pkg" directory: \n{get_files_info("calculator", "pkg")}')

print(f'result for "/bin" directory: \n{get_files_info("calculator", "/bin")}')

print(f'result for "../" directory: \n{get_files_info("calculator", "../")}')

