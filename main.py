import os


def WriteDoctor():
    with open('Doctor.txt','a') as file:
        y = 'y'
        while y == 'y' or y == 'Y' :
            id = input('Enter Doctor ID : ')
            name = input('Enter Doctor Name : ')
            age = input('Enter Doctor Age : ')
            Department = input('Enter Doctor Department : ')
            file.write(id + '\t' + name + '\t' + age  + '\t' + Department  + '\n')
            y = input('Do You Want To Enter Another Doctor ?? (y/n) : ')
        print('File Saved Successfully')


def ReadDoctor():
    try:
        with open('Doctor.txt','r') as file:
            print( 'ID \t Name \t Age \t Department')
            print('-------------------------------------')
            for x in file :
                print( x , end='' )
        print('\n-------------------------------------')
    except FileNotFoundError:
        print('No Doctor Records Found. Please add some records first.')


def SearchDoctor():
    try:
        ch = 0
        with open('Doctor.txt','r') as file:
            name = input('Enter Doctor Name To Search : ')
            
            for x in file :
                List =x.split('\t')
                if len(List) > 1 and List[1] == name :
                    print( 'ID \t Name \t Age \t Department')
                    print('-------------------------------------')
                    print( x , end='' )
                    ch = 1
        if ch ==0:
            print('Search Key Not Found')
    except FileNotFoundError:
        print('No Doctor Records Found. Please add some records first.')
            

def UpdateDoctor():
    try:
        name = input('Enter Doctor Name To Update : ')
        lines = []
        found = False
        
        with open('Doctor.txt','r') as file:
            for x in file:
                List = x.split('\t')
                if len(List) > 1 and List[1] == name:
                    print('Enter New Doctor Information : ')
                    id = input('Enter New Doctor ID : ')
                    new_name = input('Enter New Doctor Name : ')
                    age = input('Enter New Doctor Age : ')
                    Department = input('Enter New Doctor Department : ')
                    lines.append(id + '\t' + new_name + '\t' + age  + '\t' + Department  + '\n')
                    found = True
                else:
                    lines.append(x)
        
        if found:
            with open('Doctor.txt','w') as file:
                file.writelines(lines)
            print('Doctor Updated Successfully')
        else:
            print('Search Key Not Found')
    except FileNotFoundError:
        print('No Doctor Records Found. Please add some records first.')



def DeleteDoctor():
    y = 'y'
    while y =='y' or y == 'Y' :
        try:
            name = input('Enter Doctor Name To Delete : ')
            ch = 0
            
            with open('Doctor.txt','r') as file:
                with open('TempDoctor.txt','w') as tempFile:
                    for x in file :
                        List =x.split('\t')
                        if len(List) > 1 and List[1] == name :
                            ch = 1
                        else :
                            tempFile.write(x)
            
            if ch == 0:
                print('Search Key Not Found')
                if os.path.exists('TempDoctor.txt'):
                    os.remove('TempDoctor.txt')
            else:
                if os.path.exists('Doctor.txt'):
                    os.remove('Doctor.txt')
                os.rename('TempDoctor.txt','Doctor.txt')
                print('Doctor Deleted Successfully')
                ReadDoctor()
            y = input('Do You Want To Delete Another Doctor ?? (y/n): ')
        except FileNotFoundError:
            print('No Doctor Records Found. Please add some records first.')
            break
            


ch = 0
while ch != 6 :
    print('''
    (1) To Enter Doctor Information Record
    (2) To Read Doctor Information Record
    (3) To Search In Doctor Information Record
    (4) To Update Doctor Information Record
    (5) To Delete Doctor Information Record
    (6) To Exit ''')
    try:
        ch = int(input('\nWhat Do You Want To Do : '))
        
        if ch == 1 :
            WriteDoctor()
        elif ch == 2 :
            ReadDoctor()
        elif ch == 3 :
            SearchDoctor()
        elif ch == 4 :
            UpdateDoctor()
        elif ch == 5 :
            DeleteDoctor()
        elif ch == 6 :
            exit()
        else :
            print('Invalid Entry \n')
    except ValueError:
        print('Invalid Entry. Please enter a number between 1 and 6.\n')
