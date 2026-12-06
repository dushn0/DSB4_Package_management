import os
import subprocess
import sys


def main():
    if os.path.basename(sys.prefix) != 'jestfile':
        raise EnvironmentError('Нужно окружение jestfile')

    subprocess.run(
        [sys.executable, '-m', 'pip', 'install',
         '--upgrade', '-r', 'D:/School 21/DSB4_Package_management_ID_1577671-1/src/ex02/requirements.txt'],
        check=True,
    )

    libraries = subprocess.check_output(
        [sys.executable, '-m', 'pip', 'freeze'],
        text=True,
    )

    print(libraries, end='')

    with open('D:/School 21/DSB4_Package_management_ID_1577671-1/src/ex02/requirement.txt', 'w') as file:
        file.write(libraries)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(error)
        sys.exit(1)